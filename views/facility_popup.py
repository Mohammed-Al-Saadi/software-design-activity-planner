"""Builds the HTML shown in the popup of a map pin. No Qt in here, so it is easy to test."""

import html


def _format_value(value):
    """Convert nested API data into readable HTML."""
    if isinstance(value, dict):
        return "".join(
            f"<details><summary>{html.escape(str(key))}</summary>"
            f"{_format_value(item)}</details>"
            for key, item in value.items()
            if key not in ("geometries", "coordinates")
            and item is not None
            and item != ""
        )

    if isinstance(value, list):
        return "<ul>" + "".join(
            f"<li>{_format_value(item)}</li>"
            for item in value
        ) + "</ul>"

    if value is None or value == "":
        return ""

    text = str(value)

    if text.startswith(("https://", "http://")):
        url = html.escape(text, quote=True)
        return f'<a href="{url}" target="_blank">{url}</a>'

    return html.escape(text)


def build_popup_html(data):
    """Return the popup HTML for one facility (the raw LIPAS dict)."""
    location = data.get("location") or {}
    facility_type = data.get("type") or {}

    details = {
        "Type": facility_type.get("type-code"),
        "Address": location.get("address"),
        "Postal code": location.get("postal-code"),
        "City": location.get("postal-office"),
        "Status": data.get("status"),
        "Description": data.get("comment"),
        "Activities": data.get("activities"),
        "Owner": data.get("owner"),
        "Phone": data.get("phone-number"),
        "Email": data.get("email"),
        "Website": data.get("www"),
    }

    name = html.escape(
        str(data.get("name") or "Unnamed facility")
    )

    content = ""

    for label, value in details.items():
        if value is None or value == "":
            continue

        content += (
            f"<p><b>{html.escape(label)}:</b> "
            f"{_format_value(value)}</p>"
        )

    return (
        "<div>"
        f"<h3>{name}</h3>"
        f"{content}"
        "</div>"
    )