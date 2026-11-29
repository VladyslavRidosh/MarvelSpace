
from accounts.models import User
from posts.models import PostMedia, Story


models = [
    ("Avatars", User.objects.exclude(avatar=""), "avatar"),
    ("Banners", User.objects.exclude(banner=""), "banner"),
    ("Post media", PostMedia.objects.exclude(file=""), "file"),
    ("Stories", Story.objects.exclude(file=""), "file"),
]

total = 0
missing = []

for label, queryset, field in models:
    print(f"\n{label}")

    checked = 0

    for obj in queryset:
        file = getattr(obj, field)
        total += 1
        checked += 1

        if not file.storage.exists(file.name):
            missing.append((label, file.name))

    print(f"Checked: {checked}")

print("\n========== SUMMARY ==========")
print("Total checked:", total)
print("Missing files:", len(missing))

for label, name in missing:
    print("MISSING:", label, name)
