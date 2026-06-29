"""CZML reference string builder."""


def ref(object_id: str, *properties: str, local: bool = False) -> str:
    """Build a CZML reference string.

    Parameters
    ----------
    object_id : str
        The target object ID.
    *properties : str
        Dot-separated property path segments (e.g. ``"billboard", "color"``).
    local : bool, default False
        If True, prefix with ``#`` for a same-document reference.

    Returns
    -------
    str
        A CZML reference string like ``"Satellite/billboard/image"``
        or ``"#target/position#velocity"``.

    Examples
    --------
    >>> ref("Satellite", "billboard", "image")
    'Satellite/billboard/image'
    >>> ref("target", "position", local=True)
    '#target/position'
    """
    parts = [object_id, *properties]
    result = "/".join(parts)
    if local:
        result = "#" + result
    return result
