import os
import requests

import config
from errors import FetchException
import http.client

session = requests.session()


def login_form():
    response = session.get("https://client.sodipress.com/Account/Login")
    if response.status_code != http.client.OK:
        raise FetchException("could not fetch")
    return response


def login(token):
    response = session.post(
        "https://client.sodipress.com/Account/Login",
        data={
            "username": os.environ["SODIPRESS_USERNAME"],
            "password": os.environ["SODIPRESS_PASSWORD"],
            "__RequestVerificationToken": token,
            "ReturnUrl": "/",
        },
    )
    if response.status_code != http.client.OK:
        raise FetchException("could not fetch")


def fetch_consultations(page):
    response = session.post(
        "https://client.sodipress.com/MesMarches/ResultatsMesMarchesByPage",
        data={
            "Listeactivite[]": ["1015", "1016", "2001", "4003"],
            "Nordre": "",
            "Nappeloffre": "",
            "operateur[]": ["0", "0"],
            "motcle[]": ["", "", ""],
            "dateparutiondebut": config.FROM,
            "dateparutionfin": config.TO,
            "datelimitedebut": "",
            "datelimitefin": "",
            "idregion": "-1",
            "reservepme": "on",
            "qualificationavec": "on",
            "AvecDao": "false",
            "caution": "",
            "operateurcaution": "<=",
            "estimation": "",
            "operateurestimation": "<=",
            "typeReponse": "",
            "publics": "true",
            "rectif": "",
            "pvvisite": "on",
            "trierPar": "dateparution",
            "sortDirection": "desc",
            "periode": "",
            "PageSize": "50",
            "pg": page,
        },
        headers={
            "Content-Type": "application/x-www-form-urlencoded",
        },
    )

    if response.status_code != http.client.OK:
        raise FetchException("could not fetch")

    return response
