import java.util.*;

public class Main {
    // Registro para almacenar datos de contacto (usando record de Java 16+)
    public static class Contacto {
        private final String nombre;
        private final String categoria;
        private final String telefono;
        private final String email;
        private final String direccion;
        private final String personaReferencia;
        private final String horario;
        private final String web;

        public Contacto(String nombre, String categoria, String telefono, 
                       String email, String direccion, String personaReferencia, 
                       String horario, String web) {
            this.nombre = nombre;
            this.categoria = categoria;
            this.telefono = telefono;
            this.email = email;
            this.direccion = direccion;
            this.personaReferencia = personaReferencia;
            this.horario = horario;
            this.web = web;
        }

        @Override
        public String toString() {
            return "Contacto{" +
                    "nombre='" + nombre + '\'' +
                    ", categoria='" + categoria + '\'' +
                    ", telefono='" + telefono + '\'' +
                    ", email='" + email + '\'' +
                    ", direccion='" + direccion + '\'' +
                    ", personaReferencia='" + personaReferencia + '\'' +
                    ", horario='" + horario + '\'' +
                    ", web='" + web + '\'' +
                    '}';
        }
    }

    public static List<Contacto> getContactosManuales() {
        return List.of(
            new Contacto(
                "Policía Local de Alcobendas",
                "Institución",
                "91 666 00 00",
                "policialocal@alcobendas.org",
                "Plaza de la Constitución, 1 - 28100 Alcobendas",
                "Comisario Principal",
                "Lunes a Viernes: 8:00-14:00 y 16:00-20:00",
                "https://www.alcobendas.org"
            ),
            new Contacto(
                "Teléfono de Emergencia",
                "Emergencias",
                "092",
                "",
                "",
                "",
                "24 horas",
                ""
            ),
            new Contacto(
                "Unidad de Proximidad",
                "Proximidad",
                "91 666 01 23",
                "proximidad@alcobendas.org",
                "C/ María Zambrano, 5 - 28100 Alcobendas",
                "Inspector/a de Proximidad",
                "Lunes a Viernes: 9:00-14:00",
                "https://www.alcobendas.org"
            )
        );
    }

    public static void buscarPorFuente(String fuente) {
        String separator = "-".repeat(60);
        System.out.println(separator);
        System.out.println("BÚSQUEDA DE DATOS - POLICÍA LOCAL ALCobendas");
        System.out.println(separator);
        System.out.println();
        System.out.println("Consulta: Alcobendas Policía Local");
        System.out.println("Fuente: " + fuente);
        System.out.println();

        List<Contacto> contactos;
        
        switch (fuente) {
            case "manual":
                contactos = getContactosManuales();
                break;
            case "web":
                System.out.println("[INFO] Búsqueda web simulada");
                contactos = List.of(
                    new Contacto(
                        "Policía Local Alcobendas",
                        "Institución",
                        "91 666 00 00",
                        "policialocal@alcobendas.org",
                        "Plaza de la Constitución, 1",
                        "Comisario Principal",
                        "Lunes a Viernes 8:00-14:00/16:00-20:00",
                        "https://www.alcobendas.org"
                    )
                );
                break;
            default:
                contactos = getContactosManuales();
        }

        System.out.println("Resultados encontrados: " + contactos.size());
        System.out.println();

        // Mostrar en formato tabla
        for (int i = 0; i < contactos.size(); i++) {
            Contacto c = contactos.get(i);
            System.out.println((i + 1) + ". " + c.nombre);
            System.out.println("   Categoría: " + c.categoria);
            System.out.println("   Teléfono: " + c.telefono);
            System.out.println("   Email: " + c.email);
            System.out.println("   Dirección: " + c.direccion);
            System.out.println("   Persona referencia: " + c.personaReferencia);
            System.out.println("   Horario: " + c.horario);
            System.out.println("   Web: " + c.web);
            System.out.println();
        }

            }

    public static void main(String[] args) {
        String fuente = "manual";
        
        // Parsear argumentos simples
        for (int i = 0; i < args.length; i++) {
            if (args[i].equals("-s") || args[i].equals("--source")) {
                fuente = args[++i];
            }
        }

        buscarPorFuente(fuente);
    }
}