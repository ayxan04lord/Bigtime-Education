from django import template
from django.utils.html import format_html
from apps.core.models import SocialNetwork

register = template.Library()


@register.inclusion_tag("includes/social_networks.html")
def show_social_networks(style="icons", size="medium"):
    """
    Sosial şəbəkələri göstərir

    Args:
        style: 'icons' (sadə ikonlar), 'buttons' (dairəvi buttonlar), 'list' (siyahı)
        size: 'small', 'medium', 'large', 'xl'
    """
    social_networks = SocialNetwork.objects.filter(is_active=True).order_by(
        "order", "platform"
    )

    # Ölçü mapping-i
    size_classes = {
        "small": {
            "icon": "text-sm",
            "button": "w-8 h-8 text-sm",
            "spacing": "space-x-2",
        },
        "medium": {
            "icon": "text-lg",
            "button": "w-10 h-10 text-base",
            "spacing": "space-x-3",
        },
        "large": {
            "icon": "text-xl",
            "button": "w-12 h-12 text-lg",
            "spacing": "space-x-4",
        },
        "xl": {
            "icon": "text-2xl",
            "button": "w-16 h-16 text-xl",
            "spacing": "space-x-5",
        },
    }

    return {
        "social_networks": social_networks,
        "style": style,
        "size": size,
        "size_classes": size_classes.get(size, size_classes["medium"]),
    }


@register.simple_tag
def social_icon(network, size="medium", style="icon"):
    """
    Tək sosial şəbəkə ikonu göstərir

    Args:
        network: SocialNetwork obyekti
        size: 'small', 'medium', 'large', 'xl'
        style: 'icon', 'button'
    """
    if not network:
        return ""

    size_classes = {
        "small": {"icon": "text-sm", "button": "w-8 h-8 text-sm"},
        "medium": {"icon": "text-lg", "button": "w-10 h-10 text-base"},
        "large": {"icon": "text-xl", "button": "w-12 h-12 text-lg"},
        "xl": {"icon": "text-2xl", "button": "w-16 h-16 text-xl"},
    }

    size_class = size_classes.get(size, size_classes["medium"])

    if style == "button":
        return format_html(
            '<a href="{}" target="_blank" rel="noopener noreferrer" '
            'class="{} {} rounded-full flex items-center justify-center text-white transition hover-scale" '
            'aria-label="{}">'
            '<i class="{} {}"></i>'
            "</a>",
            network.get_formatted_url(),
            size_class["button"],
            network.bg_color_class,
            network.get_platform_display(),
            network.icon_class,
            size_class["icon"],
        )
    else:  # icon style
        return format_html(
            '<a href="{}" target="_blank" rel="noopener noreferrer" '
            'class="{} {} transition" aria-label="{}">'
            '<i class="{} {}"></i>'
            "</a>",
            network.get_formatted_url(),
            network.text_color_class,
            size_class["icon"],
            network.get_platform_display(),
            network.icon_class,
            size_class["icon"],
        )
