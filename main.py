"""

@-*- coding: utf-8 -*-
@ 创建人员：fch
@ 创建时间：2025/11/5

"""

import pytest
import os


pytest.main()
os.system('allure generate ./report/xml -o ./report/html --clean')

if __name__ == '__main__':
    print('a')