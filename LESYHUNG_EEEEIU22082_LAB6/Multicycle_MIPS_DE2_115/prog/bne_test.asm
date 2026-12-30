# bne_test.asm - Lab 12 directed test program:
#   Verifies BNE (taken forward, taken backward 3x in loop, not-taken exit)
#   alongside all 10 baseline instructions -> 13/13 states, 19/19 transitions.
#   Writes Mem[80] = 7 and Mem[84] = 7 (words 20 and 21, outside code words 0..18).
main:   addi $2, $0, 4        # $2 = 4 (loop counter)
        addi $3, $0, 0        # $3 = 0 (sum accumulator)
        addi $4, $0, 1        # $4 = 1 (step)
        bne  $2, $3, loop     # bne TAKEN forward (4 != 0)
        addi $3, $0, 99       # skipped trap
loop:   add  $3, $3, $2       # $3 += $2  -> 4, 7, 9, 10
        sub  $2, $2, $4       # $2 -= 1   -> 3, 2, 1, 0
        bne  $2, $0, loop     # bne TAKEN backward 3x, then NOT TAKEN when $2 == 0
        or   $5, $3, $4       # $5 = 10 | 1 = 11
        and  $6, $5, $3       # $6 = 11 & 10 = 10
        slt  $7, $4, $6       # $7 = (1 < 10) = 1
        beq  $7, $0, bad      # beq NOT TAKEN
        addi $6, $6, -3       # $6 = 10 - 3 = 7
        sw   $6, 80($0)       # Mem[80] = 7
        lw   $2, 80($0)       # $2 = Mem[80] = 7
        beq  $2, $6, ok       # beq TAKEN
bad:    addi $2, $0, 99       # skipped trap
ok:     j    end              # jump to end
end:    sw   $2, 84($0)       # Mem[84] = 7
