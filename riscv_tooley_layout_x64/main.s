.section .text
.globl _start

_start:
    # Initialize stack pointer
    li sp, 0x80000000
    
    # Call main entry point
    jal ra, main

_infinite_loop:
    wfi
    j _infinite_loop
