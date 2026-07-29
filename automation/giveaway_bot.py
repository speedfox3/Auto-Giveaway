from pathlib import Path
from playwright.sync_api import TimeoutError


class GiveawayBot:

    def __init__(self, page):
        self.page = page

    def cargar_urls(self, archivo):

        contenido = Path(archivo).read_text(encoding="utf-8")

        urls = [
            linea.strip()
            for linea in contenido.splitlines()
            if linea.strip()
        ]

        # Eliminar duplicados manteniendo el orden
        urls = list(dict.fromkeys(urls))

        return urls

    def participar(self, url):

        print(f"\nAbriendo:")
        print(url)

        try:

            # Abrir página
            self.page.goto(url, wait_until="domcontentloaded")

            self.page.wait_for_timeout(1500)

            # Buscar botones
            botones = self.page.locator("button")

            if botones.count() == 0:
                print("❌ No se encontraron botones.")
                return "ERROR"

            boton = botones.first

            print(f"Botón: {boton.inner_text()}")

            # Click
            boton.click()

            print("Click realizado.")

            # Esperar un poco
            self.page.wait_for_timeout(1500)

            # -------- VALIDACIÓN --------

            try:

                self.page.wait_for_selector(
                    "text=Gracias por tu participación",
                    timeout=3000
                )

                print("✅ Participación confirmada.")

                return "PARTICIPO"

            except TimeoutError:

                print("⚠️ No apareció el mensaje de confirmación.")

                return "DESCONOCIDO"

        except Exception as e:

            print("❌ Error:", e)

            return "ERROR"