package dam;

import java.util.Scanner;

/**
 * Lo que se ve de valora-java: el menú, las preguntas y las respuestas.
 * Lee con Scanner y escribe con println y printf; las cuentas las pide a Calculos.
 * Los datos (las notas, total y los pesos) los crea main y llegan como parámetros.
 */
public class Menu {

    // Las categorías que se valoran: una columna de la matriz de notas para cada una
    public static final String[] CATEGORIAS = {"Docente", "Materiales", "Clases"};

    // Cuántas valoraciones caben como máximo: las filas de la matriz
    public static final int MAX_VALORACIONES = 30;

    // Las notas van del 1 al 5
    public static final int NOTA_MAXIMA = 5;

    // ── El menú ──────────────────────────────────────────────────────────
    public static void mostrarMenu() {
        System.out.println();
        System.out.println("=== valora-java ===");
        System.out.println("1. Nueva valoración");
        System.out.println("2. Ver el resumen");
        System.out.println("3. Cambiar los pesos");
        System.out.println("4. Ver la mejor valoración");
        System.out.println("5. Crear 10 valoraciones al azar");
        System.out.println("0. Salir");
        System.out.print("Opción: ");
    }

    // ── Leer un número ───────────────────────────────────────────────────
    // Pregunta hasta que se escribe un entero entre minimo y maximo, y lo devuelve.
    // Sirve para las notas (del 1 al 5) y para los pesos (del 1 al 10)
    public static int leerEntero(Scanner teclado, String pregunta, int minimo, int maximo) {
        int numero;
        while (true) {
            System.out.print(pregunta + " (" + minimo + "-" + maximo + "): ");
            try {
                numero = Integer.parseInt(teclado.nextLine());
                if (numero >= minimo && numero <= maximo) {
                    break;      // número válido: se sale del bucle
                }
                System.out.println("  Escribe un número del " + minimo + " al " + maximo + ".");
            } catch (NumberFormatException e) {
                System.out.println("  Escribe un número del " + minimo + " al " + maximo + ".");
            }
        }
        return numero;
    }

    // ── 1. Nueva valoración ──────────────────────────────────────────────
    // Pide una nota por categoría y la guarda en la fila que recibe.
    // La fila es un array: lo que se guarda aquí queda en la matriz de main
    public static void nuevaValoracion(Scanner teclado, int[] fila) {
        for (int categoria = 0; categoria < CATEGORIAS.length; categoria++) {
            fila[categoria] = leerEntero(teclado, CATEGORIAS[categoria], 1, NOTA_MAXIMA);
        }
    }
}
