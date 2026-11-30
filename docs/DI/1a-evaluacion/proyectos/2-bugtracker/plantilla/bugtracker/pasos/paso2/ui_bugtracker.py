# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'bugtracker.ui'
##
## Created by: Qt User Interface Compiler version 6.12.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QHBoxLayout, QHeaderView,
    QLabel, QLineEdit, QMainWindow, QMenuBar,
    QSizePolicy, QStatusBar, QTableWidget, QTableWidgetItem,
    QVBoxLayout, QWidget)

class Ui_VentanaPrincipal(object):
    def setupUi(self, VentanaPrincipal):
        if not VentanaPrincipal.objectName():
            VentanaPrincipal.setObjectName(u"VentanaPrincipal")
        VentanaPrincipal.resize(760, 520)
        VentanaPrincipal.setMinimumSize(QSize(480, 320))
        self.centralwidget = QWidget(VentanaPrincipal)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout = QVBoxLayout(self.centralwidget)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.lblBuscar = QLabel(self.centralwidget)
        self.lblBuscar.setObjectName(u"lblBuscar")

        self.horizontalLayout.addWidget(self.lblBuscar)

        self.txtBuscar = QLineEdit(self.centralwidget)
        self.txtBuscar.setObjectName(u"txtBuscar")

        self.horizontalLayout.addWidget(self.txtBuscar)


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.lblIncidencias = QLabel(self.centralwidget)
        self.lblIncidencias.setObjectName(u"lblIncidencias")

        self.verticalLayout.addWidget(self.lblIncidencias)

        self.tblIncidencias = QTableWidget(self.centralwidget)
        if (self.tblIncidencias.columnCount() < 5):
            self.tblIncidencias.setColumnCount(5)
        __qtablewidgetitem = QTableWidgetItem()
        self.tblIncidencias.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tblIncidencias.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tblIncidencias.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tblIncidencias.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tblIncidencias.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        self.tblIncidencias.setObjectName(u"tblIncidencias")
        self.tblIncidencias.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tblIncidencias.setTabKeyNavigation(False)
        self.tblIncidencias.setSelectionMode(QAbstractItemView.SelectionMode.SingleSelection)
        self.tblIncidencias.setSelectionBehavior(QAbstractItemView.SelectionBehavior.SelectRows)

        self.verticalLayout.addWidget(self.tblIncidencias)

        VentanaPrincipal.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(VentanaPrincipal)
        self.menubar.setObjectName(u"menubar")
        self.menubar.setGeometry(QRect(0, 0, 760, 22))
        VentanaPrincipal.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(VentanaPrincipal)
        self.statusbar.setObjectName(u"statusbar")
        VentanaPrincipal.setStatusBar(self.statusbar)
#if QT_CONFIG(shortcut)
        self.lblBuscar.setBuddy(self.txtBuscar)
        self.lblIncidencias.setBuddy(self.tblIncidencias)
#endif // QT_CONFIG(shortcut)
        QWidget.setTabOrder(self.txtBuscar, self.tblIncidencias)

        self.retranslateUi(VentanaPrincipal)

        QMetaObject.connectSlotsByName(VentanaPrincipal)
    # setupUi

    def retranslateUi(self, VentanaPrincipal):
        VentanaPrincipal.setWindowTitle(QCoreApplication.translate("VentanaPrincipal", u"bugtracker", None))
        self.lblBuscar.setText(QCoreApplication.translate("VentanaPrincipal", u"&Buscar:", None))
#if QT_CONFIG(tooltip)
        self.txtBuscar.setToolTip(QCoreApplication.translate("VentanaPrincipal", u"Muestra solo las incidencias que contienen este texto", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(accessibility)
        self.txtBuscar.setAccessibleName(QCoreApplication.translate("VentanaPrincipal", u"Buscar incidencias", None))
#endif // QT_CONFIG(accessibility)
        self.lblIncidencias.setText(QCoreApplication.translate("VentanaPrincipal", u"&Incidencias:", None))
        ___qtablewidgetitem = self.tblIncidencias.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("VentanaPrincipal", u"ID", None))
        ___qtablewidgetitem1 = self.tblIncidencias.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("VentanaPrincipal", u"T\u00edtulo", None))
        ___qtablewidgetitem2 = self.tblIncidencias.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("VentanaPrincipal", u"Tipo", None))
        ___qtablewidgetitem3 = self.tblIncidencias.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("VentanaPrincipal", u"Prioridad", None))
        ___qtablewidgetitem4 = self.tblIncidencias.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("VentanaPrincipal", u"Estado", None))
#if QT_CONFIG(accessibility)
        self.tblIncidencias.setAccessibleName(QCoreApplication.translate("VentanaPrincipal", u"Lista de incidencias", None))
#endif // QT_CONFIG(accessibility)
    # retranslateUi

