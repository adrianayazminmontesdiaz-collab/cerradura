/*
 * Cerradura digital de dos numeros binarios
 * Tiny Tapeout - Verilog
 */

`default_nettype none

module tt_um_8bitadder6 (
    input  wire [7:0] ui_in,
    output wire [7:0] uo_out,
    input  wire [7:0] uio_in,
    output wire [7:0] uio_out,
    output wire [7:0] uio_oe,
    input  wire       ena,
    input  wire       clk,
    input  wire       rst_n
);

    // Numero ingresado
    wire [3:0] codigo;

    // Contrasena programada
    wire [3:0] clave;

    // Senal de apertura
    wire abrir;

    // Asignacion de entradas
    assign codigo = ui_in[3:0];
    assign clave  = uio_in[3:0];

    // Comparacion de los dos numeros
    assign abrir = (codigo == clave);

    // Salida de la cerradura
    assign uo_out = {7'b0000000, abrir};

    // Pines no utilizados
    assign uio_out = 8'b00000000;
    assign uio_oe  = 8'b00000000;

    // Entradas no utilizadas
    wire _unused = &{
        ena, clk, rst_n,
        ui_in[7:4],
        uio_in[7:4],
        1'b0
    };

endmodule

`default_nettype wire
