package dam;

/**
 * Las cuentas de valora-java. Aquí no hay Scanner ni println:
 * cada método recibe datos y devuelve un resultado. Los usa Menu.
 *
 * Las notas están en una matriz: una fila por valoración y una columna por categoría.
 * Solo cuentan las primeras «total» filas: las demás aún están vacías.
 * Los pesos están en un array: uno por categoría, en el mismo orden que las columnas.
 */
public class Calculos {

    // Cuántas estrellas tiene la escala: una por cada nota, del 1 al 5
    public static final int ESTRELLAS = 5;

    // ── Las notas de una categoría ───────────────────────────────────────
    // Las notas de la columna, como texto: "4, 5, 3"
    public static String unir(int[][] notas, int total, int categoria) {
        String texto = "";
        for (int fila = 0; fila < total; fila++) {
            if (fila > 0) {
                texto = texto + ", ";   // la coma va antes de cada nota, menos de la primera
            }
            texto = texto + notas[fila][categoria];
        }
        return texto;
    }

    // La media de la columna: su suma entre el número de valoraciones.
    // (double) evita la división entera: 9 / 2 da 4, pero (double) 9 / 2 da 4.5
    public static double media(int[][] notas, int total, int categoria) {
        int suma = 0;
        for (int fila = 0; fila < total; fila++) {
            suma = suma + notas[fila][categoria];
        }
        return (double) suma / total;
    }

    // ── Para mostrar ─────────────────────────────────────────────────────
    // Redondea a un decimal: 3.8333 → 3.8
    public static double redondear(double numero) {
        return Math.round(numero * 10) / 10.0;
    }

    // Un * por cada estrella y un - por cada una que falta: 3.8 → "****-".
    // Se redondea primero a un decimal, como se muestra: 4.46 se ve 4.5 y da 5 estrellas
    public static String estrellas(double media) {
        int llenas = (int) Math.round(redondear(media));   // Math.round devuelve un long
        String texto = "";
        for (int estrella = 1; estrella <= ESTRELLAS; estrella++) {
            if (estrella <= llenas) {
                texto = texto + "*";
            } else {
                texto = texto + "-";
            }
        }
        return texto;
    }

    // ── Los pesos ────────────────────────────────────────────────────────
    // La suma de todos los pesos
    public static int sumaPesos(int[] pesos) {
        int suma = 0;
        for (int categoria = 0; categoria < pesos.length; categoria++) {
            suma = suma + pesos[categoria];
        }
        return suma;
    }

    // Lo que cuenta una categoría en la global, en porcentaje: con pesos 2, 1 y 1, la primera es el 50 %
    public static double porcentaje(int[] pesos, int categoria) {
        return 100.0 * pesos[categoria] / sumaPesos(pesos);
    }

    // La valoración global: cada media por su peso, todo sumado y dividido entre la suma de los pesos
    public static double global(int[][] notas, int total, int[] pesos) {
        double sumaPonderada = 0;
        for (int categoria = 0; categoria < pesos.length; categoria++) {
            sumaPonderada = sumaPonderada + media(notas, total, categoria) * pesos[categoria];
        }
        return sumaPonderada / sumaPesos(pesos);
    }

    // ── La mejor valoración ──────────────────────────────────────────────
    // La global de una sola valoración: fila es una fila de la matriz, sus tres notas
    public static double globalDe(int[] fila, int[] pesos) {
        int sumaPonderada = 0;
        for (int categoria = 0; categoria < pesos.length; categoria++) {
            sumaPonderada = sumaPonderada + fila[categoria] * pesos[categoria];
        }
        return (double) sumaPonderada / sumaPesos(pesos);
    }

    // La fila de la valoración con la global más alta. Empieza suponiendo que es la fila 0
    // y la compara con cada una de las demás. Con > (y no >=), en un empate se queda la primera
    public static int mejor(int[][] notas, int total, int[] pesos) {
        int mejorFila = 0;
        for (int fila = 1; fila < total; fila++) {
            if (globalDe(notas[fila], pesos) > globalDe(notas[mejorFila], pesos)) {
                mejorFila = fila;
            }
        }
        return mejorFila;
    }
}
