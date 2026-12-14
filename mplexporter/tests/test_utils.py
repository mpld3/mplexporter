from datetime import datetime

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


def test_axes_properties_with_date_and_numeric_scales():
    start = datetime(2020, 1, 1)
    end = datetime(2020, 1, 3)
    fig, ax = plt.subplots()
    try:
        ax.plot([start, end], [0, 1])
        ax.set_xlim(start, end)
        props = utils.get_axes_properties(ax)
    finally:
        plt.close(fig)

    assert_equal(props['xscale'], 'date')
    assert_equal(props['xdomain'], [(2020, 0, 1, 0, 0, 0, 0),
                                    (2020, 0, 3, 0, 0, 0, 0)])
    assert_equal(props['yscale'], 'linear')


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
