package cafeteria;

import java.util.Scanner;

/**
 * La caja de una cafetería: muestra la carta, cobra pedidos y lleva
 * las cuentas de la caja hasta que se cierra.
 *
 * Todos los importes se guardan en céntimos, en un int: 1.20 € es 120.
 * Así las cuentas son exactas. Los euros y los céntimos se separan
 * solo para escribirlos: 120 / 100 da 1 y 120 % 100 da 20.
 */
public class Caja {

    // ── La carta: el precio de cada producto, en céntimos ────────────────
    static final int PRECIO_CAFE = 120;
    static final int PRECIO_INFUSION = 110;
    static final int PRECIO_TOSTADA = 180;
    static final int PRECIO_ZUMO = 250;

    // ── Los límites de lo que se puede escribir ──────────────────────────
    static final int NUM_PRODUCTOS = 4;
    static final int CANTIDAD_MAXIMA = 20;

    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);

        int opcion;
        do {
            System.out.println();
            System.out.println("=== cafeteria ===");
            System.out.println("1. Ver la carta");
            System.out.println("2. Nuevo pedido");
            System.out.println("3. Ver el resumen de la caja");
            System.out.println("0. Cerrar la caja");
            System.out.print("Opción: ");
            try {
                opcion = Integer.parseInt(teclado.nextLine());
            } catch (NumberFormatException e) {
                opcion = -1;   // no es un número: va al default
            }
            System.out.println();

            switch (opcion) {
                case 1 -> {
                    System.out.println("Carta");
                    System.out.printf("  1. %-16s %2d.%02d €%n", "Café", PRECIO_CAFE / 100, PRECIO_CAFE % 100);
                    System.out.printf("  2. %-16s %2d.%02d €%n", "Infusión", PRECIO_INFUSION / 100, PRECIO_INFUSION % 100);
                    System.out.printf("  3. %-16s %2d.%02d €%n", "Tostada", PRECIO_TOSTADA / 100, PRECIO_TOSTADA % 100);
                    System.out.printf("  4. %-16s %2d.%02d €%n", "Zumo de naranja", PRECIO_ZUMO / 100, PRECIO_ZUMO % 100);
                }
                case 2 -> {
                    int total = 0;      // acumulador: céntimos del pedido

                    while (true) {
                        // El producto: un número del 0 al 4; se repite hasta que lo sea
                        int producto;
                        while (true) {
                            System.out.printf("Producto (1-%d, 0 para terminar): ", NUM_PRODUCTOS);
                            try {
                                producto = Integer.parseInt(teclado.nextLine());
                                if (producto >= 0 && producto <= NUM_PRODUCTOS) {
                                    break;   // válido: sale del bucle
                                }
                                System.out.printf("  Escribe un número del 0 al %d.%n", NUM_PRODUCTOS);
                            } catch (NumberFormatException e) {
                                System.out.printf("  Escribe un número del 0 al %d.%n", NUM_PRODUCTOS);
                            }
                        }

                        if (producto == 0) {
                            break;   // 0: el pedido está completo
                        }

                        // La cantidad: un número del 1 al 20
                        int cantidad;
                        while (true) {
                            System.out.printf("Cantidad (1-%d): ", CANTIDAD_MAXIMA);
                            try {
                                cantidad = Integer.parseInt(teclado.nextLine());
                                if (cantidad >= 1 && cantidad <= CANTIDAD_MAXIMA) {
                                    break;   // válido: sale del bucle
                                }
                                System.out.printf("  Escribe un número del 1 al %d.%n", CANTIDAD_MAXIMA);
                            } catch (NumberFormatException e) {
                                System.out.printf("  Escribe un número del 1 al %d.%n", CANTIDAD_MAXIMA);
                            }
                        }

                        // El nombre y el precio del producto elegido
                        String nombre = "";
                        int precio = 0;
                        switch (producto) {
                            case 1 -> {
                                nombre = "Café";
                                precio = PRECIO_CAFE;
                            }
                            case 2 -> {
                                nombre = "Infusión";
                                precio = PRECIO_INFUSION;
                            }
                            case 3 -> {
                                nombre = "Tostada";
                                precio = PRECIO_TOSTADA;
                            }
                            case 4 -> {
                                nombre = "Zumo de naranja";
                                precio = PRECIO_ZUMO;
                            }
                        }

                        int importe = cantidad * precio;
                        total += importe;
                        System.out.printf(" %2d x %-16s %2d.%02d €%n", cantidad, nombre, importe / 100, importe % 100);
                    }

                    System.out.println();
                    if (total == 0) {
                        System.out.println("Pedido vacío: no se cobra nada.");
                    } else {
                        System.out.printf("Total del pedido: %d.%02d €%n", total / 100, total % 100);

                    }
                }
                case 3 -> System.out.println("Opción en preparación.");
                case 0 -> System.out.println("Caja cerrada.");
                default -> System.out.println("Opción no válida: elige una del menú.");
            }
        } while (opcion != 0);
    }
}
