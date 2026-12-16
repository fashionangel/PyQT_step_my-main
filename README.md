# PyQT_step_by_step

<h1 align="center">🧩 PyQt6 — базовые виджеты</h1>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/PyQt6-6.x-41CD52?logo=qt&logoColor=white" alt="PyQt6">
  <img src="https://img.shields.io/badge/Чтение-20%20минут-blue" alt="Time">
</p>

<p align="center">
  Короткий практический гайд: 13 виджетов, которые закрывают 90 % задач.<br>
  Каждый — с картинкой, рабочим кодом и таблицей «что умеет».
</p>

---

## 📑 Содержание

1. [Установка и первое окно](#1-установка-и-первое-окно)
2. [Как размещать виджеты](#2-как-размещать-виджеты)
3. [Сигналы: как виджет зовёт ваш код](#3-сигналы-как-виджет-зовёт-ваш-код)
4. [Базовые виджеты](#4-базовые-виджеты)
   - [QLabel](#41-qlabel--текст-и-картинки) · [QPushButton](#42-qpushbutton--кнопка) · [QLineEdit](#43-qlineedit--однострочный-ввод) · [QTextEdit](#44-qtextedit--многострочный-текст)
   - [QCheckBox](#45-qcheckbox--галочка) · [QRadioButton](#46-qradiobutton--выбор-одного-из) · [QComboBox](#47-qcombobox--выпадающий-список)
   - [QSpinBox](#48-qspinbox--число-со-стрелками) · [QSlider](#49-qslider--ползунок) · [QProgressBar](#410-qprogressbar--полоса-прогресса)
   - [QListWidget](#411-qlistwidget--список) · [QGroupBox и QTabWidget](#412-qgroupbox-и-qtabwidget--группировка) · [Диалоги](#413-диалоги-сообщения-файлы-ввод)
5. [Стилизация за 5 минут](#5-стилизация-за-5-минут)
6. [Готовое приложение: список дел](#6-готовое-приложение-список-дел)
7. [Шпаргалка и частые ошибки](#7-шпаргалка-и-частые-ошибки)

---

## 1. Установка и первое окно

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .\.venv\Scripts\Activate.ps1
pip install PyQt6
```

```python
import sys
from PyQt6.QtWidgets import QApplication, QLabel

app = QApplication(sys.argv)      # приложение — ровно одно на процесс
label = QLabel("Привет, PyQt6!")  # виджет без родителя = окно
label.resize(300, 120)
label.show()                      # виджеты создаются скрытыми
sys.exit(app.exec())              # цикл событий: пока крутится — окно живёт
```


<img width="300" height="151" alt="изображение" src="https://github.com/user-attachments/assets/56c4ae47-a68c-4212-8800-7363b8970215" />


**Шаблон, с которого начинайте любой проект:**

```python
import sys
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QLabel

class Window(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Моё окно")
        self.resize(500, 350)

        layout = QVBoxLayout(self)      # layout сразу привязан к окну
        layout.addWidget(QLabel("Контент здесь"))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = Window()
    w.show()
    sys.exit(app.exec())
```
<img width="500" height="381" alt="изображение" src="https://github.com/user-attachments/assets/f131cef2-f39b-4960-92dd-13d47959039f" />

---

## 2. Как размещать виджеты

> !!!!! Не используйте `move()` и `setGeometry()`. Только **layout'ы** — иначе интерфейс развалится при изменении размера окна.

```
QVBoxLayout            QHBoxLayout              QFormLayout
┌─────────────┐        ┌─────┬─────┬─────┐      Имя:     [Анна______]
│  виджет 1   │        │  1  │  2  │  3  │      Возраст: [28 ▲▼]
├─────────────┤        └─────┴─────┴─────┘      Город:   [Москва   ▾]
│  виджет 2   │
├─────────────┤        QGridLayout
│  виджет 3   │            col0     col1
└─────────────┘        row0 [ 7 ]  [ 8 ]  [ 9 ]
                       row1 [ 4 ]  [ 5 ]  [ 6 ]
                       row2 [    0 (на 2 колонки) ]
```

Данный код является примером, "выдранным" из контекста и самостоятельно не запускается 
```python
from PyQt6.QtWidgets import QVBoxLayout, QHBoxLayout, QGridLayout, QFormLayout

root = QVBoxLayout(self)
root.setContentsMargins(16, 16, 16, 16)   # отступы по краям
root.setSpacing(10)                        # расстояние между виджетами

row = QHBoxLayout()                        # ряд «поле + кнопка»
row.addWidget(self.edit, 1)                # 1 = stretch: забирает всё лишнее место
row.addWidget(self.btn)                    # 0 = по своему размеру
root.addLayout(row)                        # layout вкладывается в layout

root.addStretch()                          # пружина: прижимает всё выше к верху

grid = QGridLayout()
grid.addWidget(btn7, 0, 0)                 # строка, колонка
grid.addWidget(btn0, 3, 0, 1, 2)           # +растянуть на 1 строку и 2 колонки

form = QFormLayout()
form.addRow("Имя:", QLineEdit())           # подпись слева, поле справа
```

| Layout | Когда брать |
|---|---|
| `QVBoxLayout` | всё сверху вниз — базовый скелет окна |
| `QHBoxLayout` | ряд кнопок, «поле + кнопка», нижняя панель |
| `QGridLayout` | калькулятор, сетка карточек |
| `QFormLayout` | анкеты и настройки |
---
<img width="520" height="460" alt="изображение" src="https://github.com/user-attachments/assets/eb69b63e-d481-4afa-85ed-49a014001798" />

---

## 3. Сигналы: как виджет вызывает действия

Виджет не вызывает вашу функцию напрямую — он **испускает сигнал**, а вы подключаете к нему **действие**.

```mermaid
flowchart LR
    A[Пользователь жмёт кнопку] --> B[QPushButton]
    B -->|сигнал clicked| C[ваша функция]
    C --> D[QLabel.setText / список.addItem / ...]
```

```python
btn.clicked.connect(self.save)          # подключить
btn.clicked.disconnect(self.save)       # отключить
btn.clicked.connect(lambda: print("!")) # анонимная функция

# clicked всегда передаёт bool (checked). Перехватывайте его:
btn.clicked.connect(lambda checked=False: self.remove(item_id))

# в цикле lambda захватит последнее значение — берите partial:
from functools import partial
for i in range(5):
    b = QPushButton(str(i))
    b.clicked.connect(partial(self.pick, i))
```

---

## 4. Базовые виджеты

### 4.1 QLabel — текст и картинки

```
┌────────────────────────────────┐      ┌───────────┐
│ Обычный текст QLabel           │      │  🖼 logo  │
└────────────────────────────────┘      └───────────┘
┌────────────────────────────────┐
│ Длинный текст переносится      │   ← setWordWrap(True)
│ на несколько строк             │
└────────────────────────────────┘
```

Ничего не принимает от пользователя — только показывает. Умеет HTML, картинки, GIF и ссылки.

```python
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QPixmap

lbl = QLabel("Обычный текст")
lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
lbl.setWordWrap(True)
lbl.setText("<b>Жирный</b> и <a href='https://qt.io'>ссылка</a>")
lbl.setOpenExternalLinks(True)                    # клик откроет браузер

pic = QLabel()
pic.setPixmap(QPixmap("logo.png").scaled(120, 120,
              Qt.AspectRatioMode.KeepAspectRatio,
              Qt.TransformationMode.SmoothTransformation))
```

| Метод / сигнал | Что делает |
|---|---|
| `setText(str)` / `text()` | задать / прочитать текст |
| `setPixmap(QPixmap)` | показать картинку |
| `setWordWrap(True)` | перенос длинных строк |
| `setAlignment(Qt.AlignmentFlag.…)` | выравнивание текста |
| `setBuddy(field)` | Alt+буква из текста → фокус на поле |
| `linkActivated(str)` | клик по ссылке |

---

### 4.2 QPushButton — кнопка

```
 ┌───────────┐    ╔════════════╗    ┌ ─ ─ ─ ─ ─ ─ ┐
 │ Сохранить │    ║ ✔ Включено ║    │  Недоступна  │
 └───────────┘    ╚════════════╝    └ ─ ─ ─ ─ ─ ─ ┘
    обычная        checkable           disabled
```

```python
from PyQt6.QtGui import QIcon

btn = QPushButton(QIcon("save.svg"), "Сохранить")
btn.setToolTip("Сохранить файл (Ctrl+S)")
btn.setShortcut("Ctrl+S")
btn.setEnabled(False)                 # серая, не кликается
btn.clicked.connect(self.save)

toggle = QPushButton("Тёмная тема")
toggle.setCheckable(True)             # кнопка-переключатель
toggle.toggled.connect(lambda on: print("включена:", on))
```

| Метод / сигнал | Что делает |
|---|---|
| `clicked(bool)` | главный сигнал: кнопка нажата |
| `setText` / `setIcon` | надпись и иконка |
| `setEnabled(bool)` | включить / выключить |
| `setCheckable(True)` | режим переключателя |
| `toggled(bool)` | переключатель сменил состояние |
| `setChecked` / `isChecked` | задать / узнать состояние |
| `setDefault(True)` | срабатывает по Enter в диалоге |

---

### 4.3 QLineEdit — однострочный ввод

```
┌───────────────────────────────┐
│ Введите имя…                ✕ │  ← placeholder + кнопка очистки
└───────────────────────────────┘
┌───────────────────────────────┐
│ ••••••••                      │  ← режим пароля
└───────────────────────────────┘
```

```python
from PyQt6.QtGui import QIntValidator

e = QLineEdit()
e.setPlaceholderText("Введите имя…")
e.setMaxLength(32)
e.setClearButtonEnabled(True)
e.setEchoMode(QLineEdit.EchoMode.Password)   # Normal | Password | NoEcho
e.setValidator(QIntValidator(1, 100))        # пропускает только числа 1..100

e.returnPressed.connect(lambda: print("Enter:", e.text()))
e.textChanged.connect(lambda t: self.btn.setEnabled(bool(t.strip())))
```

| Метод / сигнал | Что делает |
|---|---|
| `text()` / `setText(str)` | прочитать / задать текст |
| `setPlaceholderText` | серая подсказка в пустом поле |
| `setEchoMode` | скрыть ввод (пароль) |
| `setValidator` | ограничить ввод |
| `setReadOnly(True)` | только чтение |
| `textChanged(str)` | текст изменился (в т.ч. программно) |
| `textEdited(str)` | изменил **пользователь** |
| `returnPressed()` | нажат Enter |

---

### 4.4 QTextEdit — многострочный текст

```
┌─────────────────────────────┬─┐
│ Первая строка               │█│
│ Вторая строка               │░│  ← скроллбар появляется сам
│ Третья строка               │░│
└─────────────────────────────┴─┘
```

| Виджет | Когда |
|---|---|
| `QTextEdit` | форматированный текст: HTML, Markdown, картинки |
| `QPlainTextEdit` | простой текст, логи, код — быстрый на больших объёмах |

```python
te = QTextEdit()
te.setPlainText("Обычный текст")
te.setHtml("<h2>Заголовок</h2><p>Абзац</p>")
te.setMarkdown("# Заголовок\n- пункт")
te.append("строка в конец")
te.setReadOnly(True)
print(te.toPlainText())

log = QPlainTextEdit()
log.setMaximumBlockCount(5000)      # авто-обрезка старых строк
log.appendPlainText("10:00:00  OK")
```

| Метод / сигнал | Что делает |
|---|---|
| `toPlainText()` / `setPlainText()` | текст без форматирования |
| `toHtml()` / `setHtml()` | богатый текст |
| `append(str)` | добавить строку в конец |
| `setReadOnly(bool)` | запретить редактирование |
| `textChanged()` | содержимое изменилось (без аргументов!) |

---

### 4.5 QCheckBox — галочка

```
☑ Согласен с условиями
☐ Получать рассылку
⊟ Выбрано частично  ← tristate
```

Независимый переключатель: можно отметить сколько угодно.

```python
cb = QCheckBox("Получать рассылку")
cb.setChecked(True)
cb.toggled.connect(lambda on: print("подписка:", on))

tri = QCheckBox("Частично")
tri.setTristate(True)
tri.setCheckState(Qt.CheckState.PartiallyChecked)
```

| Метод / сигнал | Что делает |
|---|---|
| `isChecked()` / `setChecked(bool)` | состояние |
| `toggled(bool)` | удобный сигнал: True/False |
| `setTristate(True)` | третье состояние «частично» |
| `checkState()` / `setCheckState()` | `Unchecked` / `PartiallyChecked` / `Checked` |
| `stateChanged(int)` | то же, но приходит **int** — сравнивайте с `Qt.CheckState.Checked.value` |

---

### 4.6 QRadioButton — выбор одного из

```
○ Малый
● Средний     ← выбран ровно один
○ Большой
```

Радио-кнопки в одном родителе взаимно исключаются автоматически. Нужны свои группы или ID — берите `QButtonGroup`.

```python
from PyQt6.QtWidgets import QRadioButton, QButtonGroup

group = QButtonGroup(self)
for i, name in enumerate(["Малый", "Средний", "Большой"]):
    rb = QRadioButton(name)
    group.addButton(rb, i)      # i — удобный ID вместо ссылки на виджет
    layout.addWidget(rb)

group.button(1).setChecked(True)
group.idClicked.connect(lambda i: print("выбран вариант", i))
```

| Метод / сигнал | Что делает |
|---|---|
| `setChecked` / `isChecked` | состояние |
| `toggled(bool)` | сработает и на включающейся, и на выключающейся |
| `QButtonGroup.addButton(rb, id)` | собрать в группу с ID |
| `group.idClicked(int)` | какая кнопка выбрана |
| `group.checkedId()` | ID текущего выбора (−1, если ничего) |

---

### 4.7 QComboBox — выпадающий список

```
┌──────────────────┬───┐
│ Fedora           │ ▾ │
└──────────────────┴───┘
   ┌────────────────────┐
   │ Ubuntu             │
   │ Fedora  ← выбран   │
   │ Arch               │
   └────────────────────┘
```

Экономит место, когда вариантов больше трёх. Главная фишка — **отдельные данные** за каждым пунктом.

```python
cb = QComboBox()
cb.addItem("Ubuntu", userData="ubuntu")   # текст ≠ значение
cb.addItem("Fedora", userData="fedora")
cb.addItems(["Arch", "Debian"])           # без данных
cb.setCurrentIndex(0)

cb.currentIndexChanged.connect(lambda i: print(i, cb.currentData()))
print(cb.currentText(), cb.currentData())

cb.setEditable(True)                      # можно вписать свой вариант
cb.setPlaceholderText("Выберите ОС")
```

| Метод / сигнал | Что делает |
|---|---|
| `addItem(text, data)` / `addItems(list)` | наполнить список |
| `currentText()` / `currentData()` | что выбрано (текст / скрытые данные) |
| `currentIndex()` / `setCurrentIndex(i)` | индекс выбора |
| `clear()` / `count()` | очистить / количество |
| `currentIndexChanged(int)` | выбор сменился (в т.ч. программно) |
| `activated(int)` | выбрал **пользователь** |

---

### 4.8 QSpinBox — число со стрелками

```
┌────────┬─┐          ┌──────────┬─┐
│  42    │▲│          │ 3.14 м   │▲│
│        │▼│          │          │▼│
└────────┴─┘          └──────────┴─┘
 QSpinBox              QDoubleSpinBox
```

Не даёт ввести мусор: диапазон и шаг заданы заранее.

```python
sp = QSpinBox()
sp.setRange(0, 100)
sp.setValue(42)
sp.setSingleStep(5)
sp.setPrefix("× ")
sp.setSuffix(" шт.")
sp.valueChanged.connect(lambda v: print("значение:", v))

dsp = QDoubleSpinBox()
dsp.setRange(0.0, 1.0)
dsp.setDecimals(3)
dsp.setSingleStep(0.01)
```

| Метод / сигнал | Что делает |
|---|---|
| `value()` / `setValue(int)` | значение |
| `setRange(min, max)` | границы |
| `setSingleStep(n)` | шаг стрелок и колёсика |
| `setPrefix` / `setSuffix` | текст до / после числа |
| `setDecimals(n)` | знаков после запятой (только Double) |
| `valueChanged(int/float)` | значение изменилось |

---

### 4.9 QSlider — ползунок

```
0 ├────────●────────────────┤ 100
           ↑ ползунок (handle)
  ▔▔▔▔▔▔▔▔ заполненная часть (sub-page)
```

Для громкости, яркости, масштаба — там, где точное число не важно.

```python
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import QSlider

s = QSlider(Qt.Orientation.Horizontal)
s.setRange(0, 100)
s.setValue(42)
s.setTickPosition(QSlider.TickPosition.TicksBelow)
s.setTickInterval(10)
s.valueChanged.connect(self.label.setNum)    # живое отображение значения

# связка со спинбоксом — синхронизация в обе стороны
s.valueChanged.connect(sp.setValue)
sp.valueChanged.connect(s.setValue)
```

| Метод / сигнал | Что делает |
|---|---|
| `setOrientation(...)` | горизонтальный / вертикальный |
| `setRange` / `setValue` / `value()` | как у спинбокса |
| `setTickPosition` / `setTickInterval` | насечки под ползунком |
| `valueChanged(int)` | любое изменение значения |
| `sliderMoved(int)` | только когда тянут мышью |

---

### 4.10 QProgressBar — полоса прогресса

```
┌────────────────────────────────┐
│██████████████░░░░░░░░░░░  62%  │
└────────────────────────────────┘
```

```python
pb = QProgressBar()
pb.setRange(0, 100)
pb.setValue(62)
pb.setFormat("%p%")        # %p — процент, %v — значение, %m — максимум
pb.setTextVisible(True)

pb.setRange(0, 0)          # «бесконечная» анимация, когда прогресс неизвестен
```

| Метод | Что делает |
|---|---|
| `setRange(min, max)` | шкала; `(0, 0)` = режим ожидания |
| `setValue(n)` | текущий прогресс |
| `setFormat(str)` | текст на полосе |
| `setTextVisible(bool)` | показывать ли текст |
| `reset()` | сбросить в минимум |

> !!!!! Обновляйте прогресс из потока **только через сигнал**, иначе окно зависнет.

---

### 4.11 QListWidget — список

```
┌──────────────────────────────────┐
│ ☑ Купить молоко                  │
│ ☐ Написать отчёт   ← выделена    │
│ ☐ Позвонить в банк               │
└──────────────────────────────────┘
```

Список строк с иконками, галочками и скрытыми данными. До пары тысяч элементов — самое то.

```python
from PyQt6.QtWidgets import QListWidget, QListWidgetItem
from PyQt6.QtCore import Qt

lw = QListWidget()
lw.addItems(["Молоко", "Отчёт", "Банк"])
lw.setAlternatingRowColors(True)

item = QListWidgetItem("Задача с галочкой")
item.setFlags(item.flags() | Qt.ItemFlag.ItemIsUserCheckable)
item.setCheckState(Qt.CheckState.Unchecked)
item.setData(Qt.ItemDataRole.UserRole, {"id": 7})   # свои данные, не видимые юзеру
lw.addItem(item)

lw.currentRowChanged.connect(lambda r: print("строка", r))
lw.itemDoubleClicked.connect(lambda it: print(it.text()))
lw.itemChanged.connect(lambda it: print("галочка:", it.checkState()))

lw.takeItem(lw.currentRow())          # удалить выбранную
```

| Метод / сигнал | Что делает |
|---|---|
| `addItem` / `addItems` / `clear()` | наполнить / очистить |
| `currentRow()` / `currentItem()` | что выделено |
| `item(i)` / `count()` | доступ по индексу / количество |
| `takeItem(row)` | удалить и вернуть элемент |
| `currentRowChanged(int)` | сменилось выделение |
| `itemDoubleClicked(item)` | двойной клик |
| `itemChanged(item)` | изменился элемент (текст, галочка) |

---

### 4.12 QGroupBox и QTabWidget — группировка

```
QGroupBox                          QTabWidget
╭─ Параметры ──────────────╮       ┌──────────┬───────┬─────────┐
│ ☑ Автозагрузка           │       │ Основное │  Вид  │ Ещё     │
│ Порог: [ 10 ▲▼]          │       ├──────────┴───────┴─────────┤
╰──────────────────────────╯       │ содержимое активной вкладки│
                                   └────────────────────────────┘
```

```python
gb = QGroupBox("Параметры")
gb.setCheckable(True)              # вся группа включается одной галочкой
inner = QVBoxLayout(gb)
inner.addWidget(QCheckBox("Автозагрузка"))
inner.addWidget(QSpinBox())

tabs = QTabWidget()
tabs.addTab(page1, "Основное")     # page1 — любой QWidget со своим layout
tabs.addTab(page2, "Вид")
tabs.currentChanged.connect(lambda i: print("вкладка", i))
```

| Метод | Что делает |
|---|---|
| `QGroupBox(title)` | рамка с заголовком вокруг группы |
| `setCheckable(True)` + `toggled(bool)` | включить/выключить всю группу |
| `QTabWidget.addTab(widget, "Имя")` | добавить вкладку |
| `setCurrentIndex(i)` / `currentIndex()` | переключить вкладку |
| `setTabsClosable(True)` + `tabCloseRequested(int)` | крестики на вкладках |

---

### 4.13 Диалоги: сообщения, файлы, ввод

```
┌─── Внимание ──────────────────────┐
│  ⚠  Удалить выбранный файл?       │
│                                   │
│              [ Да ]   [ Нет ]     │
└───────────────────────────────────┘
```

```python
from PyQt6.QtWidgets import QMessageBox, QFileDialog, QInputDialog

QMessageBox.information(self, "Готово", "Файл сохранён")
QMessageBox.warning(self, "Внимание", "Мало места на диске")
QMessageBox.critical(self, "Ошибка", "Не удалось открыть файл")

answer = QMessageBox.question(
    self, "Удалить?", "Действие необратимо.",
    QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
    QMessageBox.StandardButton.No)
if answer == QMessageBox.StandardButton.Yes:
    ...

path, _ = QFileDialog.getOpenFileName(
    self, "Открыть", "", "Картинки (*.png *.jpg);;Все файлы (*)")
folder = QFileDialog.getExistingDirectory(self, "Выберите папку")

text, ok = QInputDialog.getText(self, "Имя", "Как вас зовут?")
if ok and text:
    print(text)
```

> !!!!! Все ответы Qt6 — **полные enum'ы**: `QMessageBox.StandardButton.Yes`, а не `QMessageBox.Yes`.

---

## 5. Стилизация за 5 минут

QSS — это CSS для Qt. Одна строка меняет вид всего приложения:

```python
app.setStyle("Fusion")                                   # единая база на всех ОС
app.setStyleSheet(open("assets/dark.qss", encoding="utf-8").read())
```

### Синтаксис

```css
QPushButton#saveButton:hover {
    background-color: #3d7ebf;
    border-radius: 6px;
    padding: 6px 14px;
}
/*  тип    #objectName  состояние  */
```

| Селектор | Пример | Кого выберет |
|---|---|---|
| по типу | `QPushButton` | все кнопки |
| по имени | `#primary` | виджет с `setObjectName("primary")` |
| состояние | `QPushButton:hover` | под курсором |
| свойство | `QLineEdit[error="true"]` | с динамическим свойством |
| вложенность | `QGroupBox QCheckBox` | чекбоксы внутри группы |

Частые состояния: `:hover` `:pressed` `:checked` `:disabled` `:focus` `:selected`
Частые под-элементы: `QComboBox::drop-down` · `QCheckBox::indicator` · `QSlider::handle` · `QProgressBar::chunk` · `QTabBar::tab`

### Готовая компактная тёмная тема

<details>
<summary><b>📄 Скопировать QSS</b></summary>

```css
* { font-family: "Segoe UI", "Inter", sans-serif; font-size: 13px; outline: none; }
QWidget { background: #1e1f22; color: #e6e6e6; }

QPushButton { background: #2b2d30; border: 1px solid #3d3f43;
              border-radius: 6px; padding: 6px 14px; }
QPushButton:hover { background: #34373b; }
QPushButton:pressed { background: #3f4247; }
QPushButton:disabled { color: #6f7378; }
QPushButton#primary { background: #3d7ebf; border: none; color: white; font-weight: 600; }
QPushButton#primary:hover { background: #4a8fd4; }
QPushButton#danger { background: #a33a3a; border: none; color: white; }

QLineEdit, QTextEdit, QPlainTextEdit, QSpinBox, QDoubleSpinBox, QComboBox {
    background: #2b2d30; border: 1px solid #3d3f43; border-radius: 6px;
    padding: 5px 8px; selection-background-color: #3d7ebf;
}
QLineEdit:focus, QComboBox:focus, QSpinBox:focus { border: 1px solid #3d7ebf; }
QComboBox::drop-down { border: none; width: 20px; }
QComboBox QAbstractItemView { background: #2b2d30; border: 1px solid #3d3f43;
                             selection-background-color: #3d7ebf; }

QCheckBox, QRadioButton { spacing: 8px; background: transparent; }
QCheckBox::indicator, QRadioButton::indicator { width: 15px; height: 15px; }
QCheckBox::indicator { border: 1px solid #55585c; border-radius: 4px; background: #2b2d30; }
QCheckBox::indicator:checked { background: #3d7ebf; border-color: #3d7ebf; }
QRadioButton::indicator { border: 1px solid #55585c; border-radius: 8px; background: #2b2d30; }
QRadioButton::indicator:checked { background: #3d7ebf; border: 4px solid #2b2d30; }

QSlider::groove:horizontal { height: 6px; background: #3d3f43; border-radius: 3px; }
QSlider::sub-page:horizontal { background: #3d7ebf; border-radius: 3px; }
QSlider::handle:horizontal { background: #e6e6e6; width: 14px; margin: -5px 0; border-radius: 7px; }

QProgressBar { background: #2b2d30; border: 1px solid #3d3f43; border-radius: 6px;
               text-align: center; height: 16px; }
QProgressBar::chunk { background: #3d7ebf; border-radius: 5px; }

QListWidget { background: #26282b; alternate-background-color: #2b2d30;
              border: 1px solid #3d3f43; border-radius: 6px; padding: 4px; }
QListWidget::item { padding: 6px; border-radius: 4px; }
QListWidget::item:selected { background: #3d7ebf; color: white; }

QGroupBox { border: 1px solid #3d3f43; border-radius: 6px; margin-top: 12px; padding-top: 10px; }
QGroupBox::title { subcontrol-origin: margin; left: 10px; padding: 0 4px; color: #a9adb2; }

QTabWidget::pane { border: 1px solid #3d3f43; border-radius: 6px; top: -1px; }
QTabBar::tab { background: #26282b; padding: 7px 16px; border: 1px solid #3d3f43;
               border-bottom: none; border-top-left-radius: 6px; border-top-right-radius: 6px; }
QTabBar::tab:selected { background: #2b2d30; color: white; }

QScrollBar:vertical { background: transparent; width: 10px; }
QScrollBar::handle:vertical { background: #4a4d52; min-height: 30px; border-radius: 5px; }
QScrollBar::add-line, QScrollBar::sub-line { height: 0; }
QScrollBar::add-page, QScrollBar::sub-page { background: transparent; }
```

</details>

**Два приёма, которые решают почти всё:**

```python
save.setObjectName("primary")     # особая кнопка
delete.setObjectName("danger")    # опасная кнопка
```

```python
field.setProperty("error", True)              # подсветка ошибки
field.style().unpolish(field); field.style().polish(field)   # обязательно!
```
```css
QLineEdit[error="true"] { border: 1px solid #e05252; }
```

---

## 6. Готовое приложение: список дел

Собирает вместе `QLineEdit`, `QPushButton`, `QListWidget`, `QProgressBar`, `QLabel`, диалоги, layout'ы и QSS.

![alt text](image.png)

```python
# todo.py — python todo.py
import sys
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QApplication, QWidget, QVBoxLayout, QHBoxLayout,
                             QLineEdit, QPushButton, QListWidget, QListWidgetItem,
                             QProgressBar, QLabel, QMessageBox)

QSS = """
QWidget { background: #1e1f22; color: #e6e6e6; font-size: 13px; }
QLineEdit { background: #2b2d30; border: 1px solid #3d3f43; border-radius: 6px; padding: 6px 8px; }
QLineEdit:focus { border: 1px solid #3d7ebf; }
QPushButton { background: #2b2d30; border: 1px solid #3d3f43; border-radius: 6px; padding: 6px 14px; }
QPushButton:hover { background: #34373b; }
QPushButton#primary { background: #3d7ebf; border: none; color: white; font-weight: 600; }
QListWidget { background: #26282b; alternate-background-color: #2b2d30;
              border: 1px solid #3d3f43; border-radius: 6px; padding: 4px; }
QListWidget::item { padding: 6px; }
QListWidget::item:selected { background: #3d7ebf; color: white; }
QProgressBar { background: #2b2d30; border: 1px solid #3d3f43; border-radius: 6px;
               text-align: center; height: 16px; }
QProgressBar::chunk { background: #3d7ebf; border-radius: 5px; }
"""


class TodoApp(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Список дел")
        self.resize(480, 430)

        root = QVBoxLayout(self)
        root.setContentsMargins(16, 16, 16, 16)
        root.setSpacing(10)

        row = QHBoxLayout()
        self.edit = QLineEdit(placeholderText="Новая задача…")
        self.edit.setClearButtonEnabled(True)
        self.btn_add = QPushButton("Добавить")
        self.btn_add.setObjectName("primary")
        row.addWidget(self.edit, 1)
        row.addWidget(self.btn_add)
        root.addLayout(row)

        self.list = QListWidget()
        self.list.setAlternatingRowColors(True)
        root.addWidget(self.list, 1)

        self.bar = QProgressBar()
        root.addWidget(self.bar)

        bottom = QHBoxLayout()
        self.info = QLabel("Пока пусто")
        self.btn_del = QPushButton("Удалить выбранную")
        bottom.addWidget(self.info)
        bottom.addStretch()
        bottom.addWidget(self.btn_del)
        root.addLayout(bottom)

        # сигналы
        self.btn_add.clicked.connect(self.add_task)
        self.edit.returnPressed.connect(self.add_task)
        self.btn_del.clicked.connect(self.remove_task)
        self.list.itemChanged.connect(lambda _: self.update_stats())
        self.update_stats()

    def add_task(self):
        text = self.edit.text().strip()
        if not text:
            QMessageBox.warning(self, "Пусто", "Введите текст задачи")
            return
        item = QListWidgetItem(text)
        item.setFlags(item.flags() | Qt.ItemFlag.ItemIsUserCheckable)
        item.setCheckState(Qt.CheckState.Unchecked)
        self.list.addItem(item)
        self.edit.clear()
        self.update_stats()

    def remove_task(self):
        row = self.list.currentRow()
        if row < 0:
            QMessageBox.information(self, "Выбор", "Сначала выберите задачу")
            return
        self.list.takeItem(row)
        self.update_stats()

    def update_stats(self):
        total = self.list.count()
        done = sum(self.list.item(i).checkState() == Qt.CheckState.Checked
                   for i in range(total))
        self.bar.setValue(int(done / total * 100) if total else 0)
        self.info.setText(f"Готово {done} из {total}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    app.setStyleSheet(QSS)
    w = TodoApp()
    w.show()
    sys.exit(app.exec())
```

**Настоящий скриншот для README** можно получить прямо из кода:

```python
import os, sys
os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")   # работает даже без монитора
from PyQt6.QtWidgets import QApplication
from todo import TodoApp, QSS

app = QApplication(sys.argv)
app.setStyle("Fusion"); app.setStyleSheet(QSS)
w = TodoApp(); w.show()
w.grab().save("docs/img/app.png")
```

---

## 7. Шпаргалка и частые ошибки

### Что взять под задачу

| Задача | Виджет | Главный сигнал |
|---|---|---|
| Показать текст / картинку | `QLabel` | — |
| Действие по клику | `QPushButton` | `clicked` |
| Ввести строку / пароль | `QLineEdit` | `textChanged`, `returnPressed` |
| Много текста, лог | `QPlainTextEdit` | `textChanged` |
| Вкл/выкл опцию | `QCheckBox` | `toggled` |
| Один вариант из группы | `QRadioButton` + `QButtonGroup` | `idClicked` |
| Выбор из списка | `QComboBox` | `currentIndexChanged` |
| Точное число | `QSpinBox` | `valueChanged` |
| Приблизительное значение | `QSlider` | `valueChanged` |
| Показать прогресс | `QProgressBar` | — |
| Список элементов | `QListWidget` | `currentRowChanged`, `itemChanged` |
| Сгруппировать поля | `QGroupBox` | `toggled` |
| Разбить на экраны | `QTabWidget` | `currentChanged` |
| Спросить / предупредить | `QMessageBox` | — |

### Частые ошибки новичков

| Симптом | Лечение |
|---|---|
| Окно мелькнуло и закрылось | есть `app.exec()`? храните ссылку на окно (`self.w`, а не локальная переменная) |
| `Qt has no attribute 'AlignCenter'` | в PyQt6 только полные enum: `Qt.AlignmentFlag.AlignCenter` |
| `cannot import name 'QAction'` | в Qt6 он в `QtGui`, не в `QtWidgets` |
| Интерфейс «зависает» | долгая работа в главном потоке → `QThread` + сигналы |
| Все кнопки в цикле делают одно и то же | `functools.partial` вместо `lambda` |
| QSS покрасил всё подряд | селектор `QWidget` бьёт по всем детям — используйте `#objectName` |
| Свойство `[error="true"]` не сработало | `style().unpolish(w); style().polish(w)` |

### Мини-миграция с PyQt5

| PyQt5 | PyQt6 |
|---|---|
| `Qt.AlignCenter` | `Qt.AlignmentFlag.AlignCenter` |
| `Qt.Horizontal` | `Qt.Orientation.Horizontal` |
| `Qt.Checked` | `Qt.CheckState.Checked` |
| `QLineEdit.Password` | `QLineEdit.EchoMode.Password` |
| `QMessageBox.Yes` | `QMessageBox.StandardButton.Yes` |
| `app.exec_()` | `app.exec()` |

---
