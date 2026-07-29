import json

from automation.browser import Browser
from automation.giveaway_bot import GiveawayBot


def main():

    with open("config.json", encoding="utf-8") as f:
        config = json.load(f)

    browser = Browser(config["debug_port"])

    page = browser.connect()

    bot = GiveawayBot(page)

    urls = bot.cargar_urls("giveaways.txt")

    print(f"\nSe encontraron {len(urls)} giveaways\n")

    estadisticas = {
        "PARTICIPO": 0,
        "DESCONOCIDO": 0,
        "ERROR": 0
    }

    for i, url in enumerate(urls, start=1):

        print(f"\n========== [{i}/{len(urls)}] ==========")

        resultado = bot.participar(url)

        estadisticas[resultado] += 1

    print("\n==============================")
    print("         RESUMEN")
    print("==============================")

    print(f"Participó:      {estadisticas['PARTICIPO']}")
    print(f"Desconocidos:   {estadisticas['DESCONOCIDO']}")
    print(f"Errores:        {estadisticas['ERROR']}")

    browser.close()


if __name__ == "__main__":
    main()