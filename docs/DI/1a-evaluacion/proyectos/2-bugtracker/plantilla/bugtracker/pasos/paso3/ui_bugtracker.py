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
from PySide6.QtGui import (QAction, QBrush, QColor, QConicalGradient,
    QCursor, QFont, QFontDatabase, QGradient,
    QIcon, QImage, QKeySequence, QLinearGradient,
    QPainter, QPalette, QPixmap, QRadialGradient,
    QTransform)
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QHBoxLayout, QHeaderView,
    QLabel, QLineEdit, QMainWindow, QMenu,
    QMenuBar, QSizePolicy, QStatusBar, QTableWidget,
    QTableWidgetItem, QToolBar, QVBoxLayout, QWidget)

class Ui_VentanaPrincipal(object):
    def setupUi(self, VentanaPrincipal):
        if not VentanaPrincipal.objectName():
            VentanaPrincipal.setObjectName(u"VentanaPrincipal")
        VentanaPrincipal.resize(760, 520)
        VentanaPrincipal.setMinimumSize(QSize(480, 320))
        self.actionNueva = QAction(VentanaPrincipal)
        self.actionNueva.setObjectName(u"actionNueva")
        self.actionEditar = QAction(VentanaPrincipal)
        self.actionEditar.setObjectName(u"actionEditar")
        self.actionEliminar = QAction(VentanaPrincipal)
        self.actionEliminar.setObjectName(u"actionEliminar")
        self.actionSalir = QAction(VentanaPrincipal)
        self.actionSalir.setObjectName(u"actionSalir")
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
        self.menuArchivo = QMenu(self.menubar)
        self.menuArchivo.setObjectName(u"menuArchivo")
        self.menuEditar = QMenu(self.menubar)
        self.menuEditar.setObjectName(u"menuEditar")
        VentanaPrincipal.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(VentanaPrincipal)
        self.statusbar.setObjectName(u"statusbar")
        VentanaPrincipal.setStatusBar(self.statusbar)
        self.toolBarPrincipal = QToolBar(VentanaPrincipal)
        self.toolBarPrincipal.setObjectName(u"toolBarPrincipal")
        self.toolBarPrincipal.setToolButtonStyle(Qt.ToolButtonStyle.ToolButtonTextOnly)
        VentanaPrincipal.addToolBar(Qt.ToolBarArea.TopToolBarArea, self.toolBarPrincipal)
#if QT_CONFIG(shortcut)
        self.lblBuscar.setBuddy(self.txtBuscar)
        self.lblIncidencias.setBuddy(self.tblIncidencias)
#endif // QT_CONFIG(shortcut)
        QWidget.setTabOrder(self.txtBuscar, self.tblIncidencias)

        self.menubar.addAction(self.menuArchivo.menuAction())
        self.menubar.addAction(self.menuEditar.menuAction())
        self.menuArchivo.addAction(self.actionNueva)
        self.menuArchivo.addSeparator()
        self.menuArchivo.addAction(self.actionSalir)
        self.menuEditar.addAction(self.actionEditar)
        self.menuEditar.addAction(self.actionEliminar)
        self.toolBarPrincipal.addAction(self.actionNueva)
        self.toolBarPrincipal.addAction(self.actionEditar)
        self.toolBarPrincipal.addAction(self.actionEliminar)

        self.retranslateUi(VentanaPrincipal)

        QMetaObject.connectSlotsByName(VentanaPrincipal)
    # setupUi

    def retranslateUi(self, VentanaPrincipal):
        VentanaPrincipal.setWindowTitle(QCoreApplication.translate("VentanaPrincipal", u"bugtracker", None))
        self.actionNueva.setText(QCoreApplication.translate("VentanaPrincipal", u"&Nueva incidencia\u2026", None))
#if QT_CONFIG(statustip)
        self.actionNueva.setStatusTip(QCoreApplication.translate("VentanaPrincipal", u"Abre el di\u00e1logo para crear una incidencia", None))
#endif // QT_CONFIG(statustip)
#if QT_CONFIG(shortcut)
        self.actionNueva.setShortcut(QCoreApplication.translate("VentanaPrincipal", u"Ctrl+N", None))
#endif // QT_CONFIG(shortcut)
        self.actionEditar.setText(QCoreApplication.translate("VentanaPrincipal", u"&Editar incidencia\u2026", None))
#if QT_CONFIG(statustip)
        self.actionEditar.setStatusTip(QCoreApplication.translate("VentanaPrincipal", u"Abre la incidencia seleccionada para cambiarla", None))
#endif // QT_CONFIG(statustip)
#if QT_CONFIG(shortcut)
        self.actionEditar.setShortcut(QCoreApplication.translate("VentanaPrincipal", u"F2", None))
#endif // QT_CONFIG(shortcut)
        self.actionEliminar.setText(QCoreApplication.translate("VentanaPrincipal", u"E&liminar incidencia", None))
#if QT_CONFIG(statustip)
        self.actionEliminar.setStatusTip(QCoreApplication.translate("VentanaPrincipal", u"Elimina la incidencia seleccionada, despu\u00e9s de confirmarlo", None))
#endif // QT_CONFIG(statustip)
#if QT_CONFIG(shortcut)
        self.actionEliminar.setShortcut(QCoreApplication.translate("VentanaPrincipal", u"Del", None))
#endif // QT_CONFIG(shortcut)
        self.actionSalir.setText(QCoreApplication.translate("VentanaPrincipal", u"&Salir", None))
#if QT_CONFIG(statustip)
        self.actionSalir.setStatusTip(QCoreApplication.translate("VentanaPrincipal", u"Cierra la aplicaci\u00f3n", None))
#endif // QT_CONFIG(statustip)
#if QT_CONFIG(shortcut)
        self.actionSalir.setShortcut(QCoreApplication.translate("VentanaPrincipal", u"Ctrl+Q", None))
#endif // QT_CONFIG(shortcut)
        self.lblBuscar.setText(QCoreApplication.translate("VentanaPrincipal", u"&Buscar:", None))
#if QT_CONFIG(tooltip)
        self.txtBuscar.setToolTip(QCoreApplication.translate("VentanaPrincipal", u"Muestra solo las incidencias que contienen este texto", None))
#endif // QT_CONFIG(tooltip)
#if QT_CONFIG(accessibility)
        self.txtBuscar.setAccessibleName(QCoreApplication.translate("VentanaPrincipal", u"Buscar incidencias", None))
#endif // QT_CONFIG(accessibility)
        self.txtBuscar.setPlaceholderText(QCoreApplication.translate("VentanaPrincipal", u"Escribe para filtrar", None))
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
        self.menuArchivo.setTitle(QCoreApplication.translate("VentanaPrincipal", u"&Archivo", None))
        self.menuEditar.setTitle(QCoreApplication.translate("VentanaPrincipal", u"&Editar", None))
        self.toolBarPrincipal.setWindowTitle(QCoreApplication.translate("VentanaPrincipal", u"Barra de herramientas", None))
    # retranslateUi

