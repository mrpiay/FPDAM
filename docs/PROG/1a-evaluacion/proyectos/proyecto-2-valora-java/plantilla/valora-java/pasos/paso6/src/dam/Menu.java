package dam;

import java.util.Random;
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

    // Los límites: las notas van del 1 al 5, y los pesos, del 1 al 10
    public static final int NOTA_MAXIMA = 5;
    public static final int PESO_MAXIMO = 10;

    // Cuántas valoraciones crea de una vez la opción 5
    public static final int AL_AZAR = 10;

    // El formato de cada fila del resumen, para que las columnas queden alineadas:
    // %-12s, un texto en 12 caracteres pegado a la izquierda; %6s, en 6 pegado a la derecha
    public static final String FILA = "%-12s %6s  %-9s %5s  %s";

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

    // ── 2. Ver el resumen ────────────────────────────────────────────────
    // El peso de una categoría, en porcentaje y como texto: "33.3%"
    public static String peso(int[] pesos, int categoria) {
        return Calculos.redondear(Calculos.porcentaje(pesos, categoria)) + "%";
    }

    // La tabla: una fila por categoría y la global. Las cuentas las hace Calculos
    public static void mostrarResumen(int[][] notas, int total, int[] pesos) {
        if (total == 0) {
            System.out.println("Aún no hay valoraciones.");
            return;
        }
        System.out.println("Valoraciones: " + total);
        System.out.println();
        String cabecera = String.format(FILA, "Categoría", "Peso", "Estrellas", "Media", "Notas");
        System.out.println(cabecera);
        System.out.println("=".repeat(cabecera.length()));
        for (int categoria = 0; categoria < CATEGORIAS.length; categoria++) {
            double media = Calculos.media(notas, total, categoria);
            System.out.printf(FILA + "%n", CATEGORIAS[categoria], peso(pesos, categoria),
                    Calculos.estrellas(media), "" + Calculos.redondear(media), Calculos.unir(notas, total, categoria));
        }
        double global = Calculos.global(notas, total, pesos);
        System.out.printf(FILA + "%n", "Global", "", Calculos.estrellas(global), "" + Calculos.redondear(global), "");
    }

    // ── 3. Cambiar los pesos ─────────────────────────────────────────────
    // Como la fila en nuevaValoracion, pesos es un array: lo que se cambia aquí queda en el de main
    public static void cambiarPesos(Scanner teclado, int[] pesos) {
        System.out.println("Pesos de ahora:");
        for (int categoria = 0; categoria < CATEGORIAS.length; categoria++) {
            System.out.println("  " + CATEGORIAS[categoria] + ": " + pesos[categoria]);
        }
        for (int categoria = 0; categoria < CATEGORIAS.length; categoria++) {
            pesos[categoria] = leerEntero(teclado, "Peso de " + CATEGORIAS[categoria], 1, PESO_MAXIMO);
        }
        System.out.println("Pesos guardados.");
    }

    // ── 4. Ver la mejor valoración ───────────────────────────────────────
    // La de global más alta, con los pesos de ahora. Si hay empate, la primera
    public static void mostrarMejor(int[][] notas, int total, int[] pesos) {
        if (total == 0) {
            System.out.println("Aún no hay valoraciones.");
            return;
        }
        int mejor = Calculos.mejor(notas, total, pesos);
        int[] fila = notas[mejor];
        // Las filas empiezan en 0 y las valoraciones se cuentan desde 1: la fila 0 es la nº 1
        System.out.println("Mejor valoración: nº " + (mejor + 1) + " de " + total);
        for (int categoria = 0; categoria < CATEGORIAS.length; categoria++) {
            System.out.println("  " + CATEGORIAS[categoria] + ": " + fila[categoria]);
        }
        double global = Calculos.globalDe(fila, pesos);
        System.out.println("  Global: " + Calculos.redondear(global) + " " + Calculos.estrellas(global));
    }

    // ── 5. Crear valoraciones al azar ────────────────────────────────────
    // Rellena hasta AL_AZAR filas libres con notas al azar, sin pasar del máximo,
    // y devuelve cuántas ha creado: main las suma a total, porque total es un int
    public static int crearAlAzar(int[][] notas, int total, Random azar) {
        int crear = Math.min(AL_AZAR, MAX_VALORACIONES - total);   // 10, o las que quepan
        for (int i = 0; i < crear; i++) {
            for (int categoria = 0; categoria < CATEGORIAS.length; categoria++) {
                // nextInt(5) da de 0 a 4; con + 1, de 1 a 5
                notas[total + i][categoria] = azar.nextInt(NOTA_MAXIMA) + 1;
            }
        }
        return crear;
    }
}
