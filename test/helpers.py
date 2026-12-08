from typing import cast

from bs4 import BeautifulSoup, Tag

from py_drawio_tools.boundary_container import BoundaryContainer
from py_drawio_tools.point import Point


class DummyBoundaryContainer(BoundaryContainer):
    def __init__(self, top_left: Point, bottom_right: Point):
        self.top_left = top_left
        self.bottom_right = bottom_right


def create_tag(xml: str, tag_name: str) -> Tag:
    soup = BeautifulSoup(xml, "xml")
    return cast(Tag, soup.find(tag_name))
