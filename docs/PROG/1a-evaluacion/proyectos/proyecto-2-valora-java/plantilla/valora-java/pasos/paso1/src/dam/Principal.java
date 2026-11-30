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
                case 1 -> System.out.println("Opción en preparación.");
                case 2 -> System.out.println("Opción en preparación.");
                case 3 -> System.out.println("Opción en preparación.");
                case 4 -> System.out.println("Opción en preparación.");
                case 5 -> System.out.println("Opción en preparación.");
                case 0 -> System.out.println("Hasta pronto. Las valoraciones y los pesos no se guardan al salir.");
                default -> System.out.println("Opción no válida: elige una del menú.");
            }
        } while (opcion != 0);
    }
}
