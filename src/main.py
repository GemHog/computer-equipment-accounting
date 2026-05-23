equipment_list = []


def add_equipment(name, inventory_number, owner, status):
    equipment = {
        "name": name,
        "inventory_number": inventory_number,
        "owner": owner,
        "status": status
    }
    equipment_list.append(equipment)


def show_equipment():
    if not equipment_list:
        print("Список техники пуст.")
        return

    for index, equipment in enumerate(equipment_list, start=1):
        print(f"{index}. {equipment['name']}")
        print(f"   Инвентарный номер: {equipment['inventory_number']}")
        print(f"   Ответственный: {equipment['owner']}")
        print(f"   Статус: {equipment['status']}")
        print()


def main():
    add_equipment(
        "Ноутбук Lenovo ThinkPad",
        "INV-001",
        "Иванов И.И.",
        "В эксплуатации"
    )

    add_equipment(
        "Монитор Samsung 24",
        "INV-002",
        "Отдел бухгалтерии",
        "В эксплуатации"
    )

    show_equipment()


if __name__ == "__main__":
    main()