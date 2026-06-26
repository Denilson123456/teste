import requests
from bs4 import BeautifulSoup

class ConsultaInmetro:

    def consultar(self, numero):

        print(f"Consultando {numero}")

        return {
            "fabricante":"",
            "marca":"",
            "modelo":"",
            "situacao":"",
            "portaria":""
        }
