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
                case 2 -> System.out.println("Opción en preparación.");
                case 3 -> System.out.println("Opción en preparación.");
                case 0 -> System.out.println("Caja cerrada.");
                default -> System.out.println("Opción no válida: elige una del menú.");
            }
        } while (opcion != 0);
    }
}
