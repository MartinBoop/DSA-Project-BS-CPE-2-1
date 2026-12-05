import math
from flask import Flask, render_template, request

from ds.linked_list import LinkedList
from ds.stack import Stack
from ds.queues import Queue, Deque
from ds.binary_tree import BinaryTree
from ds.sorting import ALGORITHMS, run as run_sort, bar_heights
from ds.searching import SEARCHERS
from ds.expression import infix_to_postfix, evaluate_postfix

app = Flask(__name__)


my_list = LinkedList()
my_stack = Stack()
my_queue = Queue()
my_deque = Deque()
my_tree = BinaryTree()


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/profile')
def profile():
    return render_template('profile.html')


@app.route('/contact')
def contact():
    return render_template('contact.html')


@app.route('/works', methods=['GET', 'POST'])
def works():
    result = None
    if request.method == 'POST':
        result = request.form.get('inputString', '').upper()
    return render_template('touppercase.html', result=result)


@app.route('/works/area/circle', methods=['GET', 'POST'])
def acircle():
    result, error = None, None
    if request.method == 'POST':
        try:
            r = float(request.form.get('radius', ''))
            if r < 0:
                raise ValueError
            result = round(math.pi * r * r, 2)
        except ValueError:
            error = "Please enter a radius of 0 or more."
    return render_template('circle.html', result=result, error=error)


@app.route('/works/area/triangle', methods=['GET', 'POST'])
def atriangle():
    result, error = None, None
    if request.method == 'POST':
        try:
            b = float(request.form.get('base', ''))
            h = float(request.form.get('height', ''))
            if b < 0 or h < 0:
                raise ValueError
            result = round(0.5 * b * h, 2)
        except ValueError:
            error = "Please enter a base and height of 0 or more."
    return render_template('triangle.html', result=result, error=error)


@app.route('/works/linked-list', methods=['GET', 'POST'])
def linked_list():
    message = None
    if request.method == 'POST':
        action = request.form.get('action')
        value = request.form.get('value', '').strip()
        if not value:
            message = "Type a value first."
        elif action == 'head':
            my_list.insert_head(value)
            message = f"Added {value} to the front."
        elif action == 'tail':
            my_list.insert_tail(value)
            message = f"Added {value} to the end."
        elif action == 'after':
            target = request.form.get('after', '').strip()
            if not target:
                message = "Type the value to insert after."
            elif my_list.insert_after(target, value):
                message = f"Inserted {value} after {target}."
            else:
                message = f"{target} isn't in the list."
        elif action == 'delete':
            ok = my_list.delete(value)
            message = f"Deleted {value}." if ok else f"{value} isn't in the list."
        elif action == 'search':
            found = my_list.search(value)
            message = f"Found {value}!" if found else f"{value} isn't in the list."
    return render_template('linkedlist.html', items=my_list.to_list(), message=message)


@app.route('/works/stack', methods=['GET', 'POST'])
def stack():
    message = None
    if request.method == 'POST':
        action = request.form.get('action')
        value = request.form.get('value', '').strip()
        if action == 'push':
            if not value:
                message = "Type a value first."
            else:
                my_stack.push(value)
                message = f"Pushed {value} onto the stack."
        elif action == 'pop':
            if my_stack.is_empty():
                message = "The stack is empty, nothing to pop."
            else:
                message = f"Popped {my_stack.pop()}."
        elif action == 'peek':
            if my_stack.is_empty():
                message = "The stack is empty."
            else:
                message = f"Top of the stack is {my_stack.peek()}."
    return render_template('stack.html', items=my_stack.to_list(), message=message)


@app.route('/works/queue', methods=['GET', 'POST'])
def queue():
    message = None
    if request.method == 'POST':
        action = request.form.get('action')
        value = request.form.get('value', '').strip()
        if action == 'enqueue':
            if not value:
                message = "Type a value first."
            else:
                my_queue.enqueue(value)
                message = f"Enqueued {value} at the rear."
        elif action == 'dequeue':
            if my_queue.is_empty():
                message = "The queue is empty, nothing to dequeue."
            else:
                message = f"Dequeued {my_queue.dequeue()}."
        elif action == 'peek':
            if my_queue.is_empty():
                message = "The queue is empty."
            else:
                message = f"Front of the queue is {my_queue.peek()}."
    return render_template('queue.html', items=my_queue.to_list(), message=message)


@app.route('/works/deque', methods=['GET', 'POST'])
def deque_page():
    message = None
    if request.method == 'POST':
        action = request.form.get('action')
        value = request.form.get('value', '').strip()
        if action in ('add_front', 'add_rear'):
            if not value:
                message = "Type a value first."
            elif action == 'add_front':
                my_deque.add_front(value)
                message = f"Added {value} to the front."
            else:
                my_deque.add_rear(value)
                message = f"Added {value} to the rear."
        elif action in ('remove_front', 'remove_rear'):
            if my_deque.is_empty():
                message = "The deque is empty, nothing to remove."
            elif action == 'remove_front':
                message = f"Removed {my_deque.remove_front()} from the front."
            else:
                message = f"Removed {my_deque.remove_rear()} from the rear."
    return render_template('deque.html', items=my_deque.to_list(), message=message)


@app.route('/works/binary-tree', methods=['GET', 'POST'])
def binary_tree():
    message = None
    if request.method == 'POST':
        action = request.form.get('action')
        value = request.form.get('value', '').strip()
        if action == 'clear':
            my_tree.root = None
            message = "Tree cleared."
        elif not value:
            message = "Type a value first."
        elif action == 'insert':
            if my_tree.insert(value):
                message = f"Inserted {value}."
            else:
                message = f"{value} is already in the tree."
        elif action == 'search':
            found = my_tree.search(value)
            message = f"Found {value}!" if found else f"{value} isn't in the tree."
        elif action == 'delete':
            ok = my_tree.delete(value)
            message = f"Deleted {value}." if ok else f"{value} isn't in the tree."
    traversals = [
        ('In-order', my_tree.inorder()),
        ('Pre-order', my_tree.preorder()),
        ('Post-order', my_tree.postorder()),
        ('Level-order', my_tree.level_order()),
    ]
    return render_template('binarytree.html', tree=my_tree.to_dict(), height=my_tree.height(),
                           traversals=traversals, message=message)


ANIMATION_LIMIT = 40   # the bar / cell animations stay readable up to this many values
SPEEDS = [('slow', 'Slow'), ('medium', 'Medium'), ('fast', 'Fast')]


def parse_number(text):
    """'4' -> 4, '2.5' -> 2.5. Raises ValueError for anything else."""
    f = float(text)
    if not math.isfinite(f):
        raise ValueError(text)
    return int(f) if f.is_integer() else f


def parse_values(raw):
    """Split 'a, b c' into a list. Numbers if every item is one, else text."""
    parts = [p.strip() for p in raw.replace(',', ' ').split() if p.strip()]
    try:
        return [parse_number(p) for p in parts], True
    except ValueError:
        return parts, False


def get_speed():
    speed = request.form.get('speed', 'medium')
    return speed if speed in dict(SPEEDS) else 'medium'


@app.route('/works/sorting', methods=['GET', 'POST'])
def sorting():
    result, error, name, comparisons, original, anim = None, None, None, None, None, None
    chosen = request.form.get('algorithm', 'bubble')
    order = request.form.get('order', 'asc')
    raw = request.form.get('numbers', '')
    if request.method == 'POST':
        original, _ = parse_values(raw)
        if not original:
            error = "Type some values first, separated by commas or spaces."
        elif chosen not in ALGORITHMS:
            error = "Pick a sorting method."
        else:
            animate = len(original) <= ANIMATION_LIMIT
            name, result, comparisons, steps = run_sort(
                chosen, original, descending=(order == 'desc'), animate=animate)
            if animate:
                anim = {'labels': [str(v) for v in original],
                        'heights': bar_heights(original), 'steps': steps}
    return render_template('sorting.html', result=result, error=error, name=name,
                           comparisons=comparisons, original=original, anim=anim,
                           too_many=original is not None and len(original) > ANIMATION_LIMIT,
                           limit=ANIMATION_LIMIT, algorithms=ALGORITHMS, chosen=chosen,
                           order=order, raw=raw, speeds=SPEEDS, speed=get_speed())


@app.route('/works/searching', methods=['GET', 'POST'])
def searching():
    error, outcome, anim, note, name = None, None, None, None, None
    chosen = request.form.get('algorithm', 'linear')
    raw = request.form.get('numbers', '')
    raw_target = request.form.get('target', '')
    if request.method == 'POST':
        values, numeric = parse_values(raw)
        target = raw_target.strip()
        if not values:
            error = "Type some values first, separated by commas or spaces."
        elif not target:
            error = "Type the value to look for."
        elif chosen not in SEARCHERS:
            error = "Pick a search method."
        else:
            if numeric:
                try:
                    target = parse_number(target)
                except ValueError:
                    error = "The list is numbers, so the value to look for must be a number too."
            if not error:
                name, func, needs_sorted = SEARCHERS[chosen]
                if needs_sorted:
                    if values != sorted(values):
                        note = (f"{name} only works on a sorted list, so the values were "
                                "sorted first.")
                    values = sorted(values)
                animate = len(values) <= ANIMATION_LIMIT
                steps = [] if animate else None
                index, comparisons = func(values, target, steps)
                outcome = {'target': target, 'index': index, 'comparisons': comparisons,
                           'values': values}
                if animate:
                    anim = {'labels': [str(v) for v in values], 'target': str(target),
                            'algorithm': chosen,
                            'steps': steps}
    return render_template('searching.html', error=error, outcome=outcome, anim=anim,
                           note=note, name=name, algorithms=SEARCHERS, chosen=chosen,
                           raw=raw, target=raw_target, speeds=SPEEDS, speed=get_speed(),
                           too_many=outcome is not None and anim is None,
                           limit=ANIMATION_LIMIT)


@app.route('/works/infix-postfix', methods=['GET', 'POST'])
def infix_postfix():
    postfix, value, error, expr = None, None, None, request.form.get('expression', '')
    if request.method == 'POST':
        try:
            postfix = infix_to_postfix(expr)
            if all(t in '+-*/^' or t.replace('.', '', 1).isdigit() for t in postfix):
                value = evaluate_postfix(postfix)
        except ValueError as e:
            error = str(e)
    return render_template('infixpostfix.html', postfix=postfix, value=value,
                           error=error, expr=expr)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=True, use_reloader=False)
