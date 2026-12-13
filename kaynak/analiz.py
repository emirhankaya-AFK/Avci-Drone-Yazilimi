"""Ölçümleri tanımlayıcı istatistiklerle özetler."""
import statistics


def ozetle(veriler):
    return {
        alan: {
            "adet": len(d),
            "ortalama": statistics.mean(d),
            "medyan": statistics.median(d),
            "minimum": min(d),
            "maksimum": max(d),
            "standart_sapma": statistics.pstdev(d),
        }
        for alan, d in veriler.items()
    }
