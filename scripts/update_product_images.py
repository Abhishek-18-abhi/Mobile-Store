"""
Update all 35 product image_url fields with verified, clean product images.
Sources: GSMArena bigpic (official studio renders), Wikimedia Commons (CC photos).
"""
import os, django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'mobile_store.settings')
django.setup()

from products.models import Product

BASE = 'https://fdn2.gsmarena.com/vv/bigpic/'

IMAGE_MAP = {
    # Apple (IDs 7-13)
    7:  BASE + 'apple-iphone-15-pro.jpg',
    8:  BASE + 'apple-iphone-15.jpg',
    9:  BASE + 'apple-iphone-14-pro.jpg',
    10: BASE + 'apple-iphone-14.jpg',
    11: BASE + 'apple-iphone-13-pro.jpg',
    12: BASE + 'apple-iphone-12.jpg',
    13: BASE + 'apple-iphone-se-2022.jpg',

    # Samsung (IDs 14-19)
    14: BASE + 'samsung-galaxy-s24-ultra-5g-sm-s928.jpg',
    15: BASE + 'samsung-galaxy-s24-5g-sm-s921.jpg',
    16: BASE + 'samsung-galaxy-s23-ultra-5g.jpg',
    17: BASE + 'samsung-galaxy-s23-5g.jpg',
    18: BASE + 'samsung-galaxy-s22-5g.jpg',
    19: BASE + 'samsung-galaxy-a54.jpg',

    # Google (IDs 20-23)
    20: BASE + 'google-pixel-8-pro.jpg',
    21: BASE + 'google-pixel-8.jpg',
    22: BASE + 'google-pixel7-pro.jpg',
    23: BASE + 'google-pixel-6a.jpg',

    # OnePlus (IDs 24-27)
    24: BASE + 'oneplus-12.jpg',
    25: BASE + 'oneplus-11.jpg',
    26: BASE + 'oneplus-10-pro.jpg',
    27: BASE + 'oneplus-nord-ce3-5g.jpg',

    # Xiaomi (IDs 28-31)
    28: 'https://upload.wikimedia.org/wikipedia/commons/a/a9/Xiaomi_13_back.jpg',
    29: 'https://upload.wikimedia.org/wikipedia/commons/0/04/Xiaomi_13_front.jpg',
    30: BASE + 'xiaomi-redmi-note-12-pro-plus.jpg',
    31: 'https://upload.wikimedia.org/wikipedia/commons/4/46/Redmi_K60_Pro.jpg',

    # Nothing (IDs 32-33)
    32: BASE + 'nothing-phone2.jpg',
    33: BASE + 'nothing-phone-1.jpg',

    # Motorola (IDs 34-35)
    34: BASE + 'motorola-edge-40-pro.jpg',
    35: BASE + 'motorola-moto-g84.jpg',

    # Sony (IDs 36-37)
    36: BASE + 'sony-xperia-1-iv.jpg',
    37: 'https://upload.wikimedia.org/wikipedia/commons/7/7d/Sony_Xperia_5_IV.jpg',

    # Vivo (IDs 38-39)
    38: BASE + 'vivo-x90-pro.jpg',
    39: BASE + 'vivo-v29-pro.jpg',

    # Oppo (ID 40)
    40: BASE + 'oppo-find-x6-pro.jpg',

    # Realme (ID 41)
    41: BASE + 'realme-gt2-pro.jpg',
}

updated = 0
for pid, url in IMAGE_MAP.items():
    try:
        p = Product.objects.get(id=pid)
        old_url = p.image_url or '(empty)'
        p.image_url = url
        p.save()
        updated += 1
        print(f'[OK] ID {pid} {p.name}: {url}')
    except Product.DoesNotExist:
        print(f'[SKIP] ID {pid} not found in database')
    except Exception as e:
        print(f'[ERROR] ID {pid}: {e}')

print(f'\nDone. Updated {updated}/{len(IMAGE_MAP)} products.')
