#!/usr/bin/env python3
"""rv32asm.py - Self-contained RV32I assembler for the DSD Lab 8 instruction subset.

Supports all instructions used in the lab manual and Lab 18 extension:
  R-type: add, sub, and, or, slt
  I-type: addi, andi, ori, slti, lw, jalr, nop (pseudo)
  S-type: sw
  B-type: beq, bne
  J-type: jal

Usage: python tools/rv32asm.py prog.s out.hex
"""
import re
import sys

ABI_REGS = {
    "zero": 0, "ra": 1, "sp": 2, "gp": 3, "tp": 4,
    "t0": 5, "t1": 6, "t2": 7,
    "s0": 8, "fp": 8, "s1": 9,
    "a0": 10, "a1": 11, "a2": 12, "a3": 13, "a4": 14, "a5": 15, "a6": 16, "a7": 17,
    "s2": 18, "s3": 19, "s4": 20, "s5": 21, "s6": 22, "s7": 23, "s8": 24, "s9": 25,
    "s10": 26, "s11": 27,
    "t3": 28, "t4": 29, "t5": 30, "t6": 31,
}

def parse_reg(tok):
    t = tok.strip().lower()
    if t in ABI_REGS:
        return ABI_REGS[t]
    if t.startswith("x") and t[1:].isdigit():
        r = int(t[1:])
        if 0 <= r <= 31:
            return r
    raise ValueError(f"Unknown register: {tok!r}")

def parse_imm(tok):
    return int(tok.strip(), 0)

def parse_mem(tok):
    m = re.match(r"^\s*([+-]?(?:0x[0-9a-fA-F]+|\d+))\s*\(\s*([^)]+)\s*\)\s*$", tok)
    if not m:
        raise ValueError(f"Invalid memory operand: {tok!r}")
    return parse_imm(m.group(1)), parse_reg(m.group(2))

def check_signed(val, bits, ctx):
    lo = -(1 << (bits - 1))
    hi = (1 << (bits - 1)) - 1
    if not (lo <= val <= hi):
        raise ValueError(f"Immediate {val} out of range [{lo}, {hi}] for {ctx}")
    return val & ((1 << bits) - 1)

def encode_r(f7, rs2, rs1, f3, rd, op):
    return ((f7 & 0x7F) << 25) | ((rs2 & 0x1F) << 20) | ((rs1 & 0x1F) << 15) | ((f3 & 7) << 12) | ((rd & 0x1F) << 7) | (op & 0x7F)

def encode_i(imm, rs1, f3, rd, op):
    u = check_signed(imm, 12, "I-type")
    return (u << 20) | ((rs1 & 0x1F) << 15) | ((f3 & 7) << 12) | ((rd & 0x1F) << 7) | (op & 0x7F)

def encode_s(imm, rs2, rs1, f3, op):
    u = check_signed(imm, 12, "S-type")
    return (((u >> 5) & 0x7F) << 25) | ((rs2 & 0x1F) << 20) | ((rs1 & 0x1F) << 15) | ((f3 & 7) << 12) | ((u & 0x1F) << 7) | (op & 0x7F)

def encode_b(off, rs2, rs1, f3, op):
    if off & 1:
        raise ValueError(f"Unaligned branch offset {off}")
    u = check_signed(off, 13, "B-type")
    b12 = (u >> 12) & 1
    b11 = (u >> 11) & 1
    b10_5 = (u >> 5) & 0x3F
    b4_1 = (u >> 1) & 0xF
    return (b12 << 31) | (b10_5 << 25) | ((rs2 & 0x1F) << 20) | ((rs1 & 0x1F) << 15) | ((f3 & 7) << 12) | (b4_1 << 8) | (b11 << 7) | (op & 0x7F)

def encode_j(off, rd, op):
    if off & 1:
        raise ValueError(f"Unaligned jump offset {off}")
    u = check_signed(off, 21, "J-type")
    b20 = (u >> 20) & 1
    b19_12 = (u >> 12) & 0xFF
    b11 = (u >> 11) & 1
    b10_1 = (u >> 1) & 0x3FF
    return (b20 << 31) | (b10_1 << 21) | (b11 << 20) | (b19_12 << 12) | ((rd & 0x1F) << 7) | (op & 0x7F)

def assemble_text(text):
    labels = {}
    instrs = []
    pc = 0
    for lineno, raw in enumerate(text.splitlines(), 1):
        line = raw.split("#", 1)[0].split("//", 1)[0].strip()
        if not line:
            continue
        while ":" in line:
            lbl, rest = line.split(":", 1)
            lbl = lbl.strip()
            if lbl:
                labels[lbl] = pc
            line = rest.strip()
        if not line:
            continue
        instrs.append((pc, lineno, line))
        pc += 4

    words = []
    for pc, lineno, line in instrs:
        parts = line.split(None, 1)
        mnem = parts[0].lower()
        ops = [o.strip() for o in parts[1].split(",")] if len(parts) > 1 else []
        try:
            if mnem == "nop":
                w = 0x00000013
            elif mnem in ("add", "sub", "and", "or", "slt"):
                rd, rs1, rs2 = parse_reg(ops[0]), parse_reg(ops[1]), parse_reg(ops[2])
                f3, f7 = {
                    "add": (0, 0x00), "sub": (0, 0x20),
                    "and": (7, 0x00), "or": (6, 0x00), "slt": (2, 0x00)
                }[mnem]
                w = encode_r(f7, rs2, rs1, f3, rd, 0x33)
            elif mnem in ("addi", "andi", "ori", "slti"):
                rd, rs1, imm = parse_reg(ops[0]), parse_reg(ops[1]), parse_imm(ops[2])
                f3 = {"addi": 0, "andi": 7, "ori": 6, "slti": 2}[mnem]
                w = encode_i(imm, rs1, f3, rd, 0x13)
            elif mnem == "lw":
                rd = parse_reg(ops[0])
                imm, rs1 = parse_mem(ops[1])
                w = encode_i(imm, rs1, 2, rd, 0x03)
            elif mnem == "sw":
                rs2 = parse_reg(ops[0])
                imm, rs1 = parse_mem(ops[1])
                w = encode_s(imm, rs2, rs1, 2, 0x23)
            elif mnem in ("beq", "bne"):
                rs1, rs2, tgt = parse_reg(ops[0]), parse_reg(ops[1]), ops[2]
                off = (labels[tgt] - pc) if tgt in labels else parse_imm(tgt)
                f3 = 0 if mnem == "beq" else 1
                w = encode_b(off, rs2, rs1, f3, 0x63)
            elif mnem == "jal":
                if len(ops) == 1:
                    rd, tgt = 1, ops[0]
                else:
                    rd, tgt = parse_reg(ops[0]), ops[1]
                off = (labels[tgt] - pc) if tgt in labels else parse_imm(tgt)
                w = encode_j(off, rd, 0x6F)
            elif mnem == "jalr":
                if len(ops) == 2:
                    rd = parse_reg(ops[0])
                    imm, rs1 = parse_mem(ops[1])
                else:
                    rd, rs1, imm = parse_reg(ops[0]), parse_reg(ops[1]), parse_imm(ops[2])
                w = encode_i(imm, rs1, 0, rd, 0x67)
            else:
                raise ValueError(f"Unsupported mnemonic: {mnem}")
        except Exception as e:
            raise ValueError(f"Line {lineno} ({line!r}): {e}") from e
        words.append(w)
    return words

def assemble_file(in_path, out_path):
    with open(in_path, "r", encoding="utf-8") as f:
        words = assemble_text(f.read())
    with open(out_path, "w", encoding="utf-8") as f:
        for w in words:
            f.write(f"{w:08x}\n")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit("usage: rv32asm.py prog.s out.hex")
    assemble_file(sys.argv[1], sys.argv[2])
