# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'dialogo.ui'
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
from PySide6.QtWidgets import (QAbstractButton, QApplication, QComboBox, QDialog,
    QDialogButtonBox, QFormLayout, QLabel, QLineEdit,
    QPlainTextEdit, QSizePolicy, QVBoxLayout, QWidget)

class Ui_DialogoIncidencia(object):
    def setupUi(self, DialogoIncidencia):
        if not DialogoIncidencia.objectName():
            DialogoIncidencia.setObjectName(u"DialogoIncidencia")
        DialogoIncidencia.resize(440, 340)
        self.verticalLayout = QVBoxLayout(DialogoIncidencia)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.formLayout = QFormLayout()
        self.formLayout.setObjectName(u"formLayout")
        self.lblTitulo = QLabel(DialogoIncidencia)
        self.lblTitulo.setObjectName(u"lblTitulo")

        self.formLayout.setWidget(0, QFormLayout.ItemRole.LabelRole, self.lblTitulo)

        self.txtTitulo = QLineEdit(DialogoIncidencia)
        self.txtTitulo.setObjectName(u"txtTitulo")
        self.txtTitulo.setMaxLength(100)

        self.formLayout.setWidget(0, QFormLayout.ItemRole.FieldRole, self.txtTitulo)

        self.lblTipo = QLabel(DialogoIncidencia)
        self.lblTipo.setObjectName(u"lblTipo")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.LabelRole, self.lblTipo)

        self.cmbTipo = QComboBox(DialogoIncidencia)
        self.cmbTipo.addItem("")
        self.cmbTipo.addItem("")
        self.cmbTipo.addItem("")
        self.cmbTipo.setObjectName(u"cmbTipo")

        self.formLayout.setWidget(1, QFormLayout.ItemRole.FieldRole, self.cmbTipo)

        self.lblPrioridad = QLabel(DialogoIncidencia)
        self.lblPrioridad.setObjectName(u"lblPrioridad")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.LabelRole, self.lblPrioridad)

        self.cmbPrioridad = QComboBox(DialogoIncidencia)
        self.cmbPrioridad.addItem("")
        self.cmbPrioridad.addItem("")
        self.cmbPrioridad.addItem("")
        self.cmbPrioridad.addItem("")
        self.cmbPrioridad.setObjectName(u"cmbPrioridad")

        self.formLayout.setWidget(2, QFormLayout.ItemRole.FieldRole, self.cmbPrioridad)

        self.lblEstado = QLabel(DialogoIncidencia)
        self.lblEstado.setObjectName(u"lblEstado")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.LabelRole, self.lblEstado)

        self.cmbEstado = QComboBox(DialogoIncidencia)
        self.cmbEstado.addItem("")
        self.cmbEstado.addItem("")
        self.cmbEstado.addItem("")
        self.cmbEstado.setObjectName(u"cmbEstado")

        self.formLayout.setWidget(3, QFormLayout.ItemRole.FieldRole, self.cmbEstado)

        self.lblDescripcion = QLabel(DialogoIncidencia)
        self.lblDescripcion.setObjectName(u"lblDescripcion")

        self.formLayout.setWidget(4, QFormLayout.ItemRole.LabelRole, self.lblDescripcion)

        self.txtDescripcion = QPlainTextEdit(DialogoIncidencia)
        self.txtDescripcion.setObjectName(u"txtDescripcion")
        self.txtDescripcion.setTabChangesFocus(True)

        self.formLayout.setWidget(4, QFormLayout.ItemRole.FieldRole, self.txtDescripcion)


        self.verticalLayout.addLayout(self.formLayout)

        self.buttonBox = QDialogButtonBox(DialogoIncidencia)
        self.buttonBox.setObjectName(u"buttonBox")
        self.buttonBox.setOrientation(Qt.Orientation.Horizontal)
        self.buttonBox.setStandardButtons(QDialogButtonBox.StandardButton.Cancel|QDialogButtonBox.StandardButton.Ok)

        self.verticalLayout.addWidget(self.buttonBox)

#if QT_CONFIG(shortcut)
        self.lblTitulo.setBuddy(self.txtTitulo)
        self.lblTipo.setBuddy(self.cmbTipo)
        self.lblPrioridad.setBuddy(self.cmbPrioridad)
        self.lblEstado.setBuddy(self.cmbEstado)
        self.lblDescripcion.setBuddy(self.txtDescripcion)
#endif // QT_CONFIG(shortcut)
        QWidget.setTabOrder(self.txtTitulo, self.cmbTipo)
        QWidget.setTabOrder(self.cmbTipo, self.cmbPrioridad)
        QWidget.setTabOrder(self.cmbPrioridad, self.cmbEstado)
        QWidget.setTabOrder(self.cmbEstado, self.txtDescripcion)

        self.retranslateUi(DialogoIncidencia)
        self.buttonBox.accepted.connect(DialogoIncidencia.accept)
        self.buttonBox.rejected.connect(DialogoIncidencia.reject)

        QMetaObject.connectSlotsByName(DialogoIncidencia)
    # setupUi

    def retranslateUi(self, DialogoIncidencia):
        DialogoIncidencia.setWindowTitle(QCoreApplication.translate("DialogoIncidencia", u"Nueva incidencia", None))
        self.lblTitulo.setText(QCoreApplication.translate("DialogoIncidencia", u"&T\u00edtulo (obligatorio):", None))
        self.txtTitulo.setPlaceholderText(QCoreApplication.translate("DialogoIncidencia", u"Qu\u00e9 pasa, en una l\u00ednea", None))
        self.lblTipo.setText(QCoreApplication.translate("DialogoIncidencia", u"T&ipo:", None))
        self.cmbTipo.setItemText(0, QCoreApplication.translate("DialogoIncidencia", u"Error", None))
        self.cmbTipo.setItemText(1, QCoreApplication.translate("DialogoIncidencia", u"Mejora", None))
        self.cmbTipo.setItemText(2, QCoreApplication.translate("DialogoIncidencia", u"Nueva funcionalidad", None))

        self.lblPrioridad.setText(QCoreApplication.translate("DialogoIncidencia", u"&Prioridad:", None))
        self.cmbPrioridad.setItemText(0, QCoreApplication.translate("DialogoIncidencia", u"Baja", None))
        self.cmbPrioridad.setItemText(1, QCoreApplication.translate("DialogoIncidencia", u"Media", None))
        self.cmbPrioridad.setItemText(2, QCoreApplication.translate("DialogoIncidencia", u"Alta", None))
        self.cmbPrioridad.setItemText(3, QCoreApplication.translate("DialogoIncidencia", u"Cr\u00edtica", None))

        self.lblEstado.setText(QCoreApplication.translate("DialogoIncidencia", u"E&stado:", None))
        self.cmbEstado.setItemText(0, QCoreApplication.translate("DialogoIncidencia", u"Pendiente", None))
        self.cmbEstado.setItemText(1, QCoreApplication.translate("DialogoIncidencia", u"En proceso", None))
        self.cmbEstado.setItemText(2, QCoreApplication.translate("DialogoIncidencia", u"Resuelta", None))

        self.lblDescripcion.setText(QCoreApplication.translate("DialogoIncidencia", u"&Descripci\u00f3n:", None))
        self.txtDescripcion.setPlaceholderText(QCoreApplication.translate("DialogoIncidencia", u"Qu\u00e9 se hace, qu\u00e9 pasa y qu\u00e9 tendr\u00eda que pasar", None))
    # retranslateUi

