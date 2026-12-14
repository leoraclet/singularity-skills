#include "stm32h7xx_hal.h"
#include <string.h>

#define RX_LEN 64
extern UART_HandleTypeDef huart3;
extern DMA_HandleTypeDef hdma_usart3_rx;

static uint8_t rx_buf[RX_LEN];          /* DMA target, in AXI SRAM (D-cache enabled) */
static uint32_t frames_received;
static uint8_t frame_ready;
static uint16_t frame_len;

void uart_start(void) {
    HAL_UARTEx_ReceiveToIdle_DMA(&huart3, rx_buf, RX_LEN);
}

void HAL_UARTEx_RxEventCallback(UART_HandleTypeDef *huart, uint16_t size) {
    frame_len = size;
    frame_ready = 1;
    frames_received++;
    HAL_UARTEx_ReceiveToIdle_DMA(&huart3, rx_buf, RX_LEN);
}

void send_ack(void) {
    uint8_t ack[2] = {0x06, 0x00};
    HAL_UART_Transmit(&huart3, ack, 2, HAL_MAX_DELAY);
}

int main_loop_step(uint8_t *out) {
    while (!frame_ready) { }
    frame_ready = 0;
    memcpy(out, rx_buf, frame_len);
    send_ack();
    return frame_len;
}

uint32_t get_stats(void) {
    __disable_irq();
    uint32_t n = frames_received;
    __enable_irq();
    return n;
}
