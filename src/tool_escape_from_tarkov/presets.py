"""Named sample presets. Values are examples for the write-up."""

PRESETS = {
    'Quest Tracker': 'Escape From Tarkov entry called Quest Tracker.',
    'Ammo Notes': 'Escape From Tarkov entry called Ammo Notes.',
    'Loot ESP': 'Escape From Tarkov entry called Loot ESP.',
}


def names():
    return list(PRESETS)


def get(name):
    return PRESETS[name]
# 3nsz-7eac
