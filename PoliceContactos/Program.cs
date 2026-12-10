using System;
using System.Collections.Generic;

namespace PoliceContactos
{
    class Program
    {
        static void Main(string[] args)
        {
            Console.WriteLine("=".PadRight(60, '='));
            Console.WriteLine("BÚSQUEDA DE DATOS - POLICÍA LOCAL ALCobendas");
            Console.WriteLine("=".PadRight(60, '='));
            Console.WriteLine();

            // Parámetros por defecto
            string query = "Alcobendas Policía Local";
            string source = "manual";
            string format = "table";

            // Procesar argumentos simples
            for (int i = 0; i < args.Length; i++)
            {
                if (args[i] == "-q" || args[i] == "--query")
                {
                    query = args[++i];
                }
                else if (args[i] == "-s" || args[i] == "--source")
                {
                    source = args[++i];
                }
                else if (args[i] == "-f" || args[i] == "--format")
                {
                    format = args[++i];
                }
            }

            Console.WriteLine($"Consulta: {query}");
            Console.WriteLine($"Fuente: {source}");
            Console.WriteLine();

            // Datos manuales (implementación básica)
            List<Dictionary<string, string>> results = new List<Dictionary<string, string>>();

            if (source == "manual")
            {
                Dictionary<string, string> contacto1 = new Dictionary<string, string>
                {
                    ["nombre"] = "Policía Local de Alcobendas",
                    ["categoria"] = "Institución",
                    ["telefono"] = "91 666 00 00",
                    ["email"] = "policialocal@alcobendas.org",
                    ["direccion"] = "Plaza de la Constitución, 1 - 28100 Alcobendas",
                    ["persona_referencia"] = "Comisario Principal",
                    ["horario"] = "Lunes a Viernes: 8:00-14:00 y 16:00-20:00",
                    ["web"] = "https://www.alcobendas.org"
                };
                Dictionary<string, string> contacto2 = new Dictionary<string, string>
                {
                    ["nombre"] = "Teléfono de Emergencia",
                    ["categoria"] = "Emergencias",
                    ["telefono"] = "092",
                    ["email"] = "",
                    ["direccion"] = "",
                    ["persona_referencia"] = "",
                    ["horario"] = "24 horas",
                    ["web"] = ""
                };
                Dictionary<string, string> contacto3 = new Dictionary<string, string>
                {
                    ["nombre"] = "Unidad de Proximidad",
                    ["categoria"] = "Proximidad",
                    ["telefono"] = "91 666 01 23",
                    ["email"] = "proximidad@alcobendas.org",
                    ["direccion"] = "C/ María Zambrano, 5 - 28100 Alcobendas",
                    ["persona_referencia"] = "Inspector/a de Proximidad",
                    ["horario"] = "Lunes a Viernes: 9:00-14:00",
                    ["web"] = "https://www.alcobendas.org"
                };
                results.Add(contacto1);
                results.Add(contacto2);
                results.Add(contacto3);
            }

            Console.WriteLine($"Resultados encontrados: {results.Count}");
            Console.WriteLine();

            // Formatear salida
            if (format == "table")
            {
                for (int i = 0; i < results.Count; i++)
                {
                    var r = results[i];
                    Console.WriteLine($"{i + 1}. {r["nombre"]}");
                    Console.WriteLine($"   Categoría: {r["categoria"]}");
                    Console.WriteLine($"   Teléfono: {r["telefono"]}");
                    Console.WriteLine($"   Email: {r["email"]}");
                    Console.WriteLine($"   Dirección: {r["direccion"]}");
                    Console.WriteLine($"   Persona referencia: {r["persona_referencia"]}");
                    Console.WriteLine($"   Horario: {r["horario"]}");
                    Console.WriteLine($"   Web: {r["web"]}");
                    Console.WriteLine();
                }
            }
            else if (format == "json")
            {
                // Formato JSON simple
                Console.WriteLine("[");
                for (int i = 0; i < results.Count; i++)
                {
                    var r = results[i];
                    Console.WriteLine("  {");
                    Console.WriteLine($"    \"nombre\": \"{r["nombre"]}\",");
                    Console.WriteLine($"    \"categoria\": \"{r["categoria"]}\",");
                    Console.WriteLine($"    \"telefono\": \"{r["telefono"]}\",");
                    Console.WriteLine($"    \"email\": \"{r["email"]}\",");
                    Console.WriteLine($"    \"direccion\": \"{r["direccion"]}\",");
                    Console.WriteLine($"    \"persona_referencia\": \"{r["persona_referencia"]}\",");
                    Console.WriteLine($"    \"horario\": \"{r["horario"]}\",");
                    Console.WriteLine($"    \"web\": \"{r["web"]}\"");
                    Console.WriteLine(i < results.Count - 1 ? "  }," : "  }");
                }
                Console.WriteLine("]");
            }
            else if (format == "csv")
            {
                // Escribir CSV simple
                string csv = "nombre,categoria,telefono,email,direccion,persona_referencia,horario,web\n";
                foreach (var r in results)
                {
                    csv += $"{r["nombre"]},{r["categoria"]},{r["telefono"]},{r["email"]},{r["direccion"]},{r["persona_referencia"]},{r["horario"]},{r["web"]}\n";
                }
                Console.WriteLine(csv);
            }

            Console.WriteLine("=".PadRight(60, '='));
        }
    }
}