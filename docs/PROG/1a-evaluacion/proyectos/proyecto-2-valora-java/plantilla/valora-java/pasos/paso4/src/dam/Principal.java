package dam;

import java.util.Scanner;

/**
 * valora-java: valoraciones anónimas de docente, materiales y clases, con un menú en la terminal.
 * Las valoraciones y los pesos se guardan en memoria: al salir del programa, se pierden.
 *
 * Aquí solo está main: crea los datos y repite el menú.
 * Lo que hace cada opción está en Menu, y las cuentas, en Calculos.
 */
public class Principal {

    public static void main(String[] args) {
        Scanner teclado = new Scanner(System.in);

        // Una fila por valoración y una columna por categoría:
        // notas[0][1] es la nota de Materiales (columna 1) de la primera valoración (fila 0)
        int[][] notas = new int[Menu.MAX_VALORACIONES][Menu.CATEGORIAS.length];
        int total = 0;          // cuántas valoraciones hay: las filas ya rellenas

        // Un peso por categoría, en el mismo orden que CATEGORIAS. Al empezar, todas cuentan lo mismo
        int[] pesos = {1, 1, 1};

        int opcion;
        do {
            Menu.mostrarMenu();
            try {
                opcion = Integer.parseInt(teclado.nextLine());
            } catch (NumberFormatException e) {
                opcion = -1;    // no es un número: va al default
            }
            System.out.println();

            switch (opcion) {
                case 1 -> {
                    if (total == Menu.MAX_VALORACIONES) {
                        System.out.println("No caben más valoraciones: el máximo es " + Menu.MAX_VALORACIONES + ".");
                    } else {
                        Menu.nuevaValoracion(teclado, notas[total]);   // rellena la primera fila libre
                        total++;                                       // total es un int: se cambia aquí, en main
                        System.out.println("Valoración guardada (" + total + " en total).");
                    }
                }
                case 2 -> Menu.mostrarResumen(notas, total, pesos);
                case 3 -> Menu.cambiarPesos(teclado, pesos);
                case 4 -> System.out.println("Opción en preparación.");
                case 5 -> System.out.println("Opción en preparación.");
                case 0 -> System.out.println("Hasta pronto. Las valoraciones y los pesos no se guardan al salir.");
                default -> System.out.println("Opción no válida: elige una del menú.");
            }
        } while (opcion != 0);
    }
}
