from numpy.testing import assert_allclose, assert_equal
from matplotlib import ticker
from . import plt
from .. import utils


def test_path_data():
    circle = plt.Circle((0, 0), 1)
    vertices, codes = utils.SVG_path(circle.get_path())

    assert_allclose(vertices.shape, (25, 2))
    assert_equal(codes, ['M', 'C', 'C', 'C', 'C', 'C', 'C', 'C', 'C', 'Z'])


def test_linestyle():
    linestyles = {'solid': 'none', '-': 'none',
                  #'dashed': '6,6', '--': '6,6',
                  #'dotted': '2,2', ':': '2,2',
                  #'dashdot': '4,4,2,4', '-.': '4,4,2,4',
                  '': None, 'None': None}

    for ls, result in linestyles.items():
        line, = plt.plot([1, 2, 3], linestyle=ls)
        assert_equal(utils.get_dasharray(line), result)


def test_axis_w_fixed_formatter():
    positions, labels = [0, 1, 10], ['A','B','C']

    plt.xticks(positions, labels)
    props = utils.get_axis_properties(plt.gca().xaxis)

    assert_equal(props['tickvalues'], positions)
    # NOTE: Issue #471
    # assert_equal(props['tickformat'], labels)


def test_axis_w_funcformatter_autolocator():
    fig, ax = plt.subplots()
    ax.plot([0, 1], [0, 1])
    ax.set_xlim(0, 1)

    def formatter(value, position):
        return f"{position}:{value:.1f}"

    ax.xaxis.set_major_formatter(ticker.FuncFormatter(formatter))

    props = utils.get_axis_properties(ax.xaxis)

    assert_equal(props['tickformat_formatter'], "fixed")
    assert props['tickvalues'] is not None
    expected = [formatter(value, i)
                for i, value in enumerate(props['tickvalues'])]
    assert_equal(props['tickformat'], expected)

    plt.close(fig)


def test_figure_bg_property():
    fig, _ = plt.subplots(facecolor="#123456")
    props = utils.get_figure_properties(fig)
    assert_equal(props['figbg'], "#123456")
    plt.close(fig)


def test_axis_tick_fontcolor():
    fig, ax = plt.subplots()
    ax.plot([0, 1], [0, 1])
    ax.tick_params(axis="x", labelcolor="#ff0000")
    fig.canvas.draw()

    props = utils.get_axis_properties(ax.xaxis)
    assert_equal(props['fontcolor'], "#FF0000")
    plt.close(fig)
