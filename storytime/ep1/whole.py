# whole episode: frame(f) -> premult RGBA 1280x720
import film
OPEN=1440
_f2=None
def frame(f):
    global _f2
    if f<OPEN: return film.film(f)
    if _f2 is None:
        import film2 as _m; _f2=_m
    return _f2.film2(f)
