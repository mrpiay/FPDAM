package dam;

/**
 * Lo que se ve de valora-java: el menú, las preguntas y las respuestas.
 * Lee con Scanner y escribe con println y printf; las cuentas las pide a Calculos.
 * Los datos (las notas, total y los pesos) los crea main y llegan como parámetros.
 */
public class Menu {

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
}
