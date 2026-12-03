# SPDX-FileCopyrightText: © 2024 Tiny Tapeout
# SPDX-License-Identifier: Apache-2.0

import cocotb
from cocotb.clock import Clock
from cocotb.triggers import ClockCycles, Timer


@cocotb.test()
async def test_cerradura(dut):

    dut._log.info("Iniciando pruebas de la cerradura digital")

    # Configurar reloj
    clock = Clock(dut.clk, 10, unit="us")
    cocotb.start_soon(clock.start())

    # Inicializar entradas
    dut.ena.value = 1
    dut.ui_in.value = 0
    dut.uio_in.value = 0
    dut.rst_n.value = 0

    await ClockCycles(dut.clk, 2)
    dut.rst_n.value = 1

    # Probar todas las combinaciones
    for codigo in range(16):

        for clave in range(16):

            dut.ui_in.value = codigo
            dut.uio_in.value = clave

            # Esperar estabilizacion de las senales
            await Timer(1, unit="ns")

            # Resultado esperado
            esperado = 1 if codigo == clave else 0

            # Leer salida
            resultado = int(dut.uo_out.value)

            # Comprobar funcionamiento
            assert resultado == esperado, (
                f"Error: codigo={codigo:04b}, "
                f"clave={clave:04b}, "
                f"salida={resultado}, "
                f"esperado={esperado}"
            )

    dut._log.info("Todas las pruebas fueron exitosas")
