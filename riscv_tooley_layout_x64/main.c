/* RISC-V Bare-Metal Main Entry */
void main() {
    volatile int *leds = (volatile int*)0x40000000;
    *leds = 0x1337;
    while(1) {
        // Main loop
    }
}
