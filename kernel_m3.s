// oeneyeOS Monolithic Microkernel for Apple Silicon M3 (AArch64)
.global _start
.global _m3_trap_vector

_start:
    // Initialize EL1 stack pointer
    ldr x0, =0x80000000
    mov sp, x0

    // Zero out BSS section
    ldr x1, =__bss_start
    ldr x2, =__bss_end
1:
    cmp x1, x2
    b.ge 2f
    str wzr, [x1], #4
    b 1b

2:
    // Jump to C monolithic kernel main
    bl m3_kernel_main

_halt:
    wfi
    b _halt

_m3_trap_vector:
    // Exception / Trap handling vector for M3
    eret
