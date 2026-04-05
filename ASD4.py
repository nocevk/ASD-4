class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

class DoublyLinkedList:
    def __init__(self):
        self.head = None

    # Додавання елемента в кінець списку
    def append(self, data):
        new_node = Node(data)
        if self.head is None:
            self.head = new_node
            return
        
        current = self.head
        while current.next:
            current = current.next
            
        current.next = new_node
        new_node.prev = current

    # Друк списку
    def print_list(self):
        result = []
        current = self.head
        while current:
            result.append(str(current.data))
            current = current.next
        print(" <-> ".join(result) if result else "Список порожній")

    # Пошук за ключем
    def find(self, key):
        current = self.head
        while current:
            if current.data == key:
                return current
            current = current.next
        return None

    # Вилучення елемента за ключем (видаляємо перше входження)
    def remove(self, key):
        node = self.find(key)
        if node is None:
            return False
            
        if node == self.head:
            self.head = node.next
            if self.head:
                self.head.prev = None
        else:
            prev_node = node.prev
            prev_node.next = node.next
            if node.next:
                node.next.prev = prev_node
        return True

    # ---------------------------------------------------------
    # ЗАВДАННЯ 1 (Варіант 5)
    # Вставити 0 перед кожним числом від 2 до 7. 
    # Визначити суму чисел більших за 7.
    # ---------------------------------------------------------
    def task1_process(self):
        current = self.head
        sum_greater_than_7 = 0
        
        while current:
            # Визначаємо суму чисел > 7
            if current.data > 7:
                sum_greater_than_7 += current.data

            # Вставляємо 0 перед числом від 2 до 7
            if 2 <= current.data <= 7:
                new_node = Node(0)
                new_node.next = current
                new_node.prev = current.prev
                
                if current.prev:
                    current.prev.next = new_node
                else:
                    self.head = new_node
                    
                current.prev = new_node
                
            current = current.next
            
        return sum_greater_than_7

    # ---------------------------------------------------------
    # ЗАВДАННЯ 2 (Варіант 5)
    # Визначити максимальне з елементів і вставити його після 
    # кожного елемента зі значенням 1.
    # ---------------------------------------------------------
    def task2_process(self):
        if self.head is None:
            return

        # 1. Знаходимо максимальний елемент
        max_val = self.head.data
        current = self.head.next
        while current:
            if current.data > max_val:
                max_val = current.data
            current = current.next

        # 2. Вставляємо max_val після кожної 1 (або 1.0)
        current = self.head
        while current:
            if current.data == 1 or current.data == 1.0:
                new_node = Node(max_val)
                new_node.next = current.next
                new_node.prev = current
                
                if current.next:
                    current.next.prev = new_node
                current.next = new_node
                
                # Перестрибуємо щойно доданий елемент, щоб уникнути зациклення
                current = new_node.next
            else:
                current = current.next


# ==========================================
# ДЕМОНСТРАЦІЯ РОБОТИ
# ==========================================

print("=== ЗАВДАННЯ 1 ===")
# Створення лінійного двозв'язного списку з цілих чисел
list1 = DoublyLinkedList()
for val in [1, 5, 8, 3, 10, 7]:
    list1.append(val)

print("Початковий список:")
list1.print_list()

sum_val = list1.task1_process()
print("Список після вставки 0 перед числами від 2 до 7:")
list1.print_list()
print(f"Сума чисел, більших за 7: {sum_val}")


print("\n=== ЗАВДАННЯ 2 ===")
# Створення лінійного двозв'язного списку з дійсних чисел
list2 = DoublyLinkedList()
for val in [1.0, 5.5, 1.0, 2.3, 9.9, 1.0, 4.2]:
    list2.append(val)

print("Початковий список:")
list2.print_list()

list2.task2_process()
print("Список після вставки максимального елемента після кожної одиниці:")
list2.print_list()