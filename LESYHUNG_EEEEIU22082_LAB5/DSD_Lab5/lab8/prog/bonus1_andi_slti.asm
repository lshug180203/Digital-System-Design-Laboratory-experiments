# bonus1_andi_slti.asm - Bonus Exercise 1: verify andi (zero-ext) and slti (sign-ext)
        addi $t0, $zero, -20          # $t0 = 0xffffffec (-20)
        andi $t1, $t0, 0xffff         # zero-ext: 0xffffffec & 0x0000ffff = 0x0000ffec (NOT 0xffffffec!)
        andi $t2, $t1, 0x800f         # bit-15 set in mask: 0x0000ffec & 0x0000800f = 0x0000800c
        slti $t3, $t0, -10            # signed: -20 < -10 -> 1 (requires sign-ext of 0xfff6)
        slti $t4, $t0, -25            # signed: -20 < -25 -> 0
        slti $t5, $t1, -1             # +65516 < -1 -> 0 (signed compare!)
        slti $t6, $zero, 1            # 0 < 1 -> 1
        addi $t7, $zero, 5            # $t7 = 5
        add  $t7, $t7, $t3            # $t7 = 6
        add  $t7, $t7, $t6            # $t7 = 7
        add  $t7, $t7, $t4            # $t7 = 7 (adds 0)
        add  $t7, $t7, $t5            # $t7 = 7 (adds 0)
        sw   $t1, 80($zero)           # mem[80] = 0x0000ffec
        sw   $t2, 88($zero)           # mem[88] = 0x0000800c
        sw   $t7, 84($zero)           # mem[84] = 7 (PASS condition)
end:    j    end
