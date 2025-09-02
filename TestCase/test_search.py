"""
第一个测试用例：
我们实现了在百度selenium关键字，并点击搜索按钮，并在搜索结果中，用正则查找结果页源代码，返回数量大于10我们就认为通过。

第二个测试用例：
我们实现了，搜索selenium，然后断言搜索候选中的所有结果有没有selenium关键字。
"""

import re
import pytest
from utils.logger import log
from common.readconfig import ini
from page_object.searchpage import SearchPage


# Test 开头被 pytest 识别
class TestSearch:
    # fixture 表示在 scope(这里是function也就是test_测试函数) 之前都会运行这个方法。打开百度。
    @pytest.fixture(scope="function", autouse=True)
    def open_baidu(self, drivers):
        """打开百度网站"""
        search = SearchPage(drivers)
        search.get_url(ini.url)

    def test_001(self, drivers):
        """搜索"""
        search = SearchPage(drivers)
        search.input_search("Selenium")
        search.click_search()
        result = re.search(r"Selenium", search.get_source)
        log.info(result)
        assert result

    def test_002(self, drivers):
        """测试搜索候选"""
        search = SearchPage(drivers)
        search.input_search("Selenium")
        log.info(list(search.imagine))
        assert all(["Selenium" in i for i in search.imagine])


if __name__ == "__main__":
    pytest.main(["TestCase/test_search.py"])