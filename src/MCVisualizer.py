import arcade


def GetTreeStatistics(root):
    nodes = 0
    leaves = 0
    maxDepth = 0
    stack = [(root, 0)]

    while stack:
        node, depth = stack.pop()
        nodes += 1
        maxDepth = max(maxDepth, depth)
        if not node.Children:
            leaves += 1
        for child in node.Children:
            stack.append((child, depth + 1))

    return nodes, leaves, maxDepth


labels = {}


def Text(value, x, y, size=14):
    key = (x, y, size)
    if key not in labels:
        labels[key] = arcade.Text("", x, y, arcade.color.DARK_BLUE, size,
                                  anchor_x="center", anchor_y="center")
    labels[key].text = str(value)
    labels[key].draw()


def Button(label, x, y, active=False):
    color = arcade.color.ORANGE_PEEL if active else arcade.color.BUBBLES
    arcade.draw_lrbt_rectangle_filled(x - 75, x + 75, y - 20, y + 20, color)
    Text(label, x, y)


def ChildX(node, index):
    return 500 + (index - (len(node.Children) - 1) / 2) * 160


def DrawTree(root, node):
    if root is None:
        Text("Arborele apare dupa prima mutare a calculatorului.", 500, 250)
        return

    nodes, leaves, depth = GetTreeStatistics(root)
    Text(f"Simulari: {root.Visits}     Noduri: {nodes}     Frunze: {leaves}     Adancime: {depth}", 500, 395)
    for i, child in enumerate(node.Children):
        x = ChildX(node, i)
        arcade.draw_line(500, 300, x, 200, arcade.color.DARK_BLUE, 2)
        Button(f"Groapa {child.Move}", x, 180, child.Visits == max(c.Visits for c in node.Children))
        Text(f"Vizite: {child.Visits}", x, 135, 12)
        Text(f"Medie: {child.MeanReward():.3f}", x, 110, 12)

    label = "Radacina" if node.Parent is None else f"Groapa {node.Move}"
    Button(label, 500, 320)
    Text(f"P{node.PlayerToMove} la mutare   |   {node.Visits} vizite   |   Medie {node.MeanReward():.3f}", 500, 360, 12)
    if not node.Children:
        Text("Nod fara copii", 500, 200)
    if node.Parent:
        Button("Inapoi", 100, 50)
    Text("Click pe un copil pentru detalii. Portocaliu indica cele mai multe vizite.", 555, 50, 12)
