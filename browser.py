import sys
from PyQt5.QtCore import QUrl
from PyQt5.QtWidgets import *
from PyQt5.QtWebEngineWidgets import QWebEngineView

class Browser(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("Python Browser")
        self.resize(1400, 900)

        self.tabs = QTabWidget()
        self.tabs.setTabsClosable(True)
        self.tabs.tabCloseRequested.connect(self.close_tab)
        self.tabs.currentChanged.connect(self.update_url)

        self.setCentralWidget(self.tabs)

        navbar = QToolBar()
        self.addToolBar(navbar)

        back_btn = QAction("⬅", self)
        back_btn.triggered.connect(lambda: self.tabs.currentWidget().back())
        navbar.addAction(back_btn)

        forward_btn = QAction("➡", self)
        forward_btn.triggered.connect(lambda: self.tabs.currentWidget().forward())
        navbar.addAction(forward_btn)

        reload_btn = QAction("⟳", self)
        reload_btn.triggered.connect(lambda: self.tabs.currentWidget().reload())
        navbar.addAction(reload_btn)

        home_btn = QAction("🏠", self)
        home_btn.triggered.connect(self.go_home)
        navbar.addAction(home_btn)

        new_tab_btn = QAction("➕", self)
        new_tab_btn.triggered.connect(self.new_tab)
        navbar.addAction(new_tab_btn)

        self.url_bar = QLineEdit()
        self.url_bar.returnPressed.connect(self.navigate)
        navbar.addWidget(self.url_bar)

        self.new_tab(QUrl("https://www.google.com"), "Home")

    def new_tab(self, url=None, label="Nova Aba"):

        if url is None:
            url = QUrl("https://www.google.com")

        browser = QWebEngineView()
        browser.setUrl(url)

        i = self.tabs.addTab(browser, label)
        self.tabs.setCurrentIndex(i)

        browser.urlChanged.connect(lambda q: self.update_url(q, browser))
        browser.loadFinished.connect(
            lambda _, i=i, browser=browser: self.tabs.setTabText(i, browser.page().title())
        )

    def close_tab(self, index):

        if self.tabs.count() < 2:
            return

        self.tabs.removeTab(index)

    def update_url(self, q=None, browser=None):

        if browser != self.tabs.currentWidget():
            return

        self.url_bar.setText(q.toString())

    def navigate(self):

        url = self.url_bar.text()

        if "." not in url:
            url = "https://www.google.com/search?q=" + url

        if not url.startswith("http"):
            url = "https://" + url

        self.tabs.currentWidget().setUrl(QUrl(url))

    def go_home(self):

        self.tabs.currentWidget().setUrl(QUrl("https://www.google.com"))


app = QApplication(sys.argv)
QApplication.setApplicationName("Python Browser")

window = Browser()
window.show()

sys.exit(app.exec_())
