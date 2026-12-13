"""Uygulama mesajlarını standart hata akışına yönlendirir."""
import logging


def hazirla():
    logging.basicConfig(level=logging.INFO, format="%(levelname)s: %(message)s")
    return logging.getLogger("laboratuvar")
