from freefall.tasks import queue

for unit in ("条", "点"):
    text = f"任务清单：\n1、把以下两{unit}写入备忘录\n2、打开日历\n3、查看天气"
    items = queue.from_texts([text]).items
    print(f"以下两{unit}   {len(items)} task(s)")
    for item in items:
        print("  > " + item.replace("\n", " / "))
