# bonus3_jal_jr.asm - Bonus Exercise 3: nested subroutine calls using jal, jr, and stack ($sp)
# Computes sum_sq(4) = 4^2 + 3^2 + 2^2 + 1^2 = 30 via nested jal/jr subroutines
# Also verifies callee-saved register $s0 (= 99) is preserved across the nested call
main:   addi $sp, $zero, 240          # initialize stack pointer near top of 64-word dmem (byte 240)
        addi $s0, $zero, 99           # caller value in callee-saved $s0 (must survive sum_sq!)
        addi $a0, $zero, 4            # argument n = 4
        jal  sum_sq                   # call sum_sq(4); $ra = 0x10
        sw   $v0, 80($zero)           # mem[80] = 30 (0x0000001e)
        sw   $s0, 88($zero)           # mem[88] = 99 (0x00000063) -> proves $s0 preserved
        add  $t0, $v0, $s0            # 30 + 99 = 129
        addi $t1, $t0, -122           # 129 - 122 = 7 (depends on BOTH $v0=30 and $s0=99!)
        sw   $t1, 84($zero)           # mem[84] = 7 (PASS condition)
end:    j    end

# Non-leaf subroutine: sum_sq(n) = sum_{k=1..n} square(k)
sum_sq: addi $sp, $sp, -8             # allocate 2 words on stack
        sw   $ra, 4($sp)              # save caller return address ($ra)
        sw   $s0, 0($sp)              # save caller's $s0 (= 99)
        addi $s0, $zero, 0            # acc = 0 (overwrites $s0 inside sum_sq)
        addi $t4, $a0, 0              # k = n
sq_lp:  beq  $t4, $zero, sq_dn        # if k == 0, finish loop
        addi $a0, $t4, 0              # pass argument k in $a0
        jal  square                   # nested call: $v0 = k^2; overwrites $ra!
        add  $s0, $s0, $v0            # acc += k^2
        addi $t4, $t4, -1             # k--
        j    sq_lp
sq_dn:  addi $v0, $s0, 0              # return value $v0 = acc (= 30)
        lw   $s0, 0($sp)              # restore caller's $s0 (= 99)
        lw   $ra, 4($sp)              # restore caller's $ra (= 0x10)
        addi $sp, $sp, 8              # pop stack frame ($sp returns to 240)
        jr   $ra                      # return to main (0x10)

# Leaf subroutine: square(k) = k^2 by repeated addition
square: addi $v0, $zero, 0            # prod = 0
        addi $t5, $a0, 0              # cnt = k
mul_lp: beq  $t5, $zero, mul_dn
        add  $v0, $v0, $a0            # prod += k
        addi $t5, $t5, -1             # cnt--
        j    mul_lp
mul_dn: jr   $ra                      # return to sum_sq
