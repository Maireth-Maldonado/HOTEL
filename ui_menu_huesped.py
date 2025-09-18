# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'menu_huespedZzGYaz.ui'
##
## Created by: Qt User Interface Compiler version 6.9.1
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
from PySide6.QtWidgets import (QAbstractItemView, QApplication, QFrame, QGridLayout,
    QHBoxLayout, QHeaderView, QLabel, QLineEdit,
    QPushButton, QSizePolicy, QTableWidget, QTableWidgetItem,
    QVBoxLayout, QWidget)
import icons_rc

class Ui_huesped(object):
    def setupUi(self, huesped):
        if not huesped.objectName():
            huesped.setObjectName(u"huesped")
        huesped.resize(612, 500)
        huesped.setStyleSheet(u"QWidget {\n"
"	background-color: #dadada;\n"
"	color: white;\n"
"}\n"
"\n"
"QLabel {\n"
"	color: #1f1f1f;\n"
"	font-size: 16px;\n"
"	font-weight: bold;\n"
"}\n"
"\n"
"QPushButton {\n"
"	background-color: #298b51;\n"
"	color: white;\n"
"	border-radius: 5px;\n"
"	font-size: 16px;\n"
"	font-weight: bold;\n"
"	margin: 10px;\n"
"	padding: 10px;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"	background-color: #217342;\n"
"}\n"
"\n"
"QLineEdit {\n"
"	font-size: 16px;\n"
"	padding: 3px 10px;\n"
"	width: 100%;\n"
"	outline: none;\n"
"	color: rgb(0,0,0);\n"
"	background-color: #cccccc;\n"
"	border: 1px solid rgb(72, 72, 72);\n"
"	border-radius: 5px;\n"
"}\n"
"QComboBox{\n"
"	color: #1f1f1f;\n"
"	background-color: #cccccc;\n"
"	border-top: 0px solid #f9b749;\n"
"    border-bottom: 2px solid #1f1f1f;\n"
"	font-size: 16px;\n"
"}\n"
"\n"
"QSpinBox {\n"
"	color: #1f1f1f;\n"
"	background-color: #cccccc;\n"
"	border-top: 0px solid #f9b749;\n"
"    border-bottom: 2px solid #1f1f1f;\n"
"	font-size: 16px;\n"
"}\n"
"\n"
"QSpinBox::up-bu"
                        "tton {\n"
"	background-color:transparent\n"
"}\n"
"\n"
"QSpinBox::down-button {\n"
"	background-color:transparent\n"
"}\n"
"\n"
"QDoubleSpinBox {\n"
"	color: #1f1f1f;\n"
"	background-color: #cccccc;\n"
"	border-top: 0px solid #f9b749;\n"
"    border-bottom: 2px solid #1f1f1f;\n"
"	font-size: 16px;\n"
"}\n"
"\n"
"QDoubleSpinBox::up-button {\n"
"	background-color:transparent\n"
"}\n"
"\n"
"QDoubleSpinBox::down-button {\n"
"	background-color:transparent\n"
"}\n"
"\n"
"QRadioButton {\n"
"	color: white;\n"
"	font-size: 16px;\n"
"	font-weight: bold;\n"
"	margin: 10px;\n"
"}\n"
"\n"
"QRadioButton::indicator {\n"
"	width: 16px;\n"
"	height: 16px;\n"
"	border-radius: 10px;\n"
"	border: 2px solid gray;\n"
"	background: #333333;\n"
"}\n"
"    \n"
"QRadioButton::indicator:checked {\n"
"	background: #1f1f1f;\n"
"	border: 2px solid #1f1f1f;\n"
"}\n"
"\n"
"QTableWidget {\n"
"	background-color: #dadada;\n"
"	color: #1f1f1f;\n"
"	gridline-color:  #121212;\n"
"	alternate-background-color: #bbbbbb;\n"
"}\n"
"\n"
"QHeaderView::se"
                        "ction {\n"
"	background-color: #f0eeee;\n"
"	border: 1px solid #121212;\n"
"	color:  #1f1f1f;\n"
"	font-weight: bold;\n"
"	padding-top: 5px;\n"
"	padding-bottom: 5px;\n"
"}")
        self.gridLayout = QGridLayout(huesped)
        self.gridLayout.setSpacing(0)
        self.gridLayout.setObjectName(u"gridLayout")
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.contenedor = QWidget(huesped)
        self.contenedor.setObjectName(u"contenedor")
        self.gridLayout_2 = QGridLayout(self.contenedor)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.verticalLayout = QVBoxLayout()
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.titulo = QLabel(self.contenedor)
        self.titulo.setObjectName(u"titulo")
        self.titulo.setStyleSheet(u"margin-bottom: 10px")
        self.titulo.setTextFormat(Qt.TextFormat.AutoText)
        self.titulo.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.verticalLayout.addWidget(self.titulo)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.buscar_cedula = QLineEdit(self.contenedor)
        self.buscar_cedula.setObjectName(u"buscar_cedula")
        self.buscar_cedula.setMinimumSize(QSize(200, 0))
        self.buscar_cedula.setMaximumSize(QSize(200, 16777215))

        self.horizontalLayout.addWidget(self.buscar_cedula, 0, Qt.AlignmentFlag.AlignLeft)

        self.pb_buscar_cedula = QPushButton(self.contenedor)
        self.pb_buscar_cedula.setObjectName(u"pb_buscar_cedula")
        self.pb_buscar_cedula.setMaximumSize(QSize(1, 1))
        self.pb_buscar_cedula.setStyleSheet(u"background-color: transparent;\n"
"color: transparent;")

        self.horizontalLayout.addWidget(self.pb_buscar_cedula, 0, Qt.AlignmentFlag.AlignLeft)


        self.verticalLayout.addLayout(self.horizontalLayout)

        self.tabla_huesped = QTableWidget(self.contenedor)
        if (self.tabla_huesped.columnCount() < 5):
            self.tabla_huesped.setColumnCount(5)
        __qtablewidgetitem = QTableWidgetItem()
        self.tabla_huesped.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tabla_huesped.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tabla_huesped.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tabla_huesped.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tabla_huesped.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        self.tabla_huesped.setObjectName(u"tabla_huesped")
        self.tabla_huesped.setMaximumSize(QSize(16777215, 16777215))
        self.tabla_huesped.setFrameShape(QFrame.Shape.StyledPanel)
        self.tabla_huesped.setFrameShadow(QFrame.Shadow.Sunken)
        self.tabla_huesped.setLineWidth(1)
        self.tabla_huesped.setMidLineWidth(0)
        self.tabla_huesped.setAutoScroll(True)
        self.tabla_huesped.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tabla_huesped.setTabKeyNavigation(True)
        self.tabla_huesped.setProperty(u"showDropIndicator", True)
        self.tabla_huesped.setDragEnabled(False)
        self.tabla_huesped.setDragDropOverwriteMode(True)
        self.tabla_huesped.setAlternatingRowColors(True)
        self.tabla_huesped.setSelectionMode(QAbstractItemView.SelectionMode.NoSelection)
        self.tabla_huesped.setTextElideMode(Qt.TextElideMode.ElideRight)
        self.tabla_huesped.setShowGrid(True)
        self.tabla_huesped.setGridStyle(Qt.PenStyle.SolidLine)
        self.tabla_huesped.setSortingEnabled(False)
        self.tabla_huesped.setWordWrap(False)
        self.tabla_huesped.setCornerButtonEnabled(False)
        self.tabla_huesped.horizontalHeader().setVisible(True)
        self.tabla_huesped.horizontalHeader().setCascadingSectionResizes(False)
        self.tabla_huesped.horizontalHeader().setHighlightSections(True)
        self.tabla_huesped.horizontalHeader().setProperty(u"showSortIndicator", False)
        self.tabla_huesped.horizontalHeader().setStretchLastSection(True)
        self.tabla_huesped.verticalHeader().setVisible(False)
        self.tabla_huesped.verticalHeader().setCascadingSectionResizes(False)
        self.tabla_huesped.verticalHeader().setHighlightSections(True)
        self.tabla_huesped.verticalHeader().setProperty(u"showSortIndicator", False)
        self.tabla_huesped.verticalHeader().setStretchLastSection(False)

        self.verticalLayout.addWidget(self.tabla_huesped)

        self.pb_actualizar = QPushButton(self.contenedor)
        self.pb_actualizar.setObjectName(u"pb_actualizar")
        self.pb_actualizar.setMaximumSize(QSize(1, 1))
        self.pb_actualizar.setStyleSheet(u"background-color: transparent;\n"
"color: transparent;")

        self.verticalLayout.addWidget(self.pb_actualizar)

        self.contenedor_botones = QWidget(self.contenedor)
        self.contenedor_botones.setObjectName(u"contenedor_botones")
        self.contenedor_botones.setStyleSheet(u"QWidget {\n"
"	background-color: transparent;\n"
"/*	background-color: #1f1f1f;*/\n"
"	border-radius: 15px;\n"
"}\n"
"\n"
"QPushButton {\n"
"	background-color: transparent;\n"
"	border-radius: 5px;\n"
"	font-size: 16px;\n"
"	font-weight: bold;\n"
"	margin: 10px;\n"
"	padding: 10px;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"	background-color: #bbbbbb;\n"
"}")
        self.horizontalLayout_2 = QHBoxLayout(self.contenedor_botones)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.pb_agregar = QPushButton(self.contenedor_botones)
        self.pb_agregar.setObjectName(u"pb_agregar")
        self.pb_agregar.setStyleSheet(u"QPushButton {\n"
"	background-color: #298b51;\n"
"	color: white;\n"
"	border-radius: 5px;\n"
"	font-size: 16px;\n"
"	font-weight: bold;\n"
"	margin: 10px;\n"
"	padding: 10px;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"	background-color: rgb(53, 110, 74);\n"
"}\n"
"\n"
"")
        icon = QIcon()
        icon.addFile(u":/icons/anadirw.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pb_agregar.setIcon(icon)
        self.pb_agregar.setIconSize(QSize(20, 20))

        self.horizontalLayout_2.addWidget(self.pb_agregar, 0, Qt.AlignmentFlag.AlignHCenter)

        self.pb_editar = QPushButton(self.contenedor_botones)
        self.pb_editar.setObjectName(u"pb_editar")
        self.pb_editar.setStyleSheet(u"QPushButton {\n"
"	background-color: rgb(85, 85, 255);\n"
"	color: white;\n"
"	border-radius: 5px;\n"
"	font-size: 16px;\n"
"	font-weight: bold;\n"
"	margin: 10px;\n"
"	padding: 10px;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"	background-color: rgb(55, 55, 205);\n"
"}\n"
"\n"
"")
        icon1 = QIcon()
        icon1.addFile(u":/icons/editarw.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pb_editar.setIcon(icon1)
        self.pb_editar.setIconSize(QSize(20, 20))

        self.horizontalLayout_2.addWidget(self.pb_editar, 0, Qt.AlignmentFlag.AlignHCenter)

        self.pb_eliminar = QPushButton(self.contenedor_botones)
        self.pb_eliminar.setObjectName(u"pb_eliminar")
        self.pb_eliminar.setStyleSheet(u"QPushButton {\n"
"	background-color: rgb(194, 0, 0);\n"
"	color: white;\n"
"	border-radius: 5px;\n"
"	font-size: 16px;\n"
"	font-weight: bold;\n"
"	margin: 10px;\n"
"	padding: 10px;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"	background-color: rgb(144, 0, 0);\n"
"}\n"
"")
        icon2 = QIcon()
        icon2.addFile(u":/icons/eliminarw.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pb_eliminar.setIcon(icon2)
        self.pb_eliminar.setIconSize(QSize(20, 20))

        self.horizontalLayout_2.addWidget(self.pb_eliminar, 0, Qt.AlignmentFlag.AlignHCenter)

        self.pb_reporte = QPushButton(self.contenedor_botones)
        self.pb_reporte.setObjectName(u"pb_reporte")
        self.pb_reporte.setStyleSheet(u"QPushButton {\n"
"	background-color: #fd7e14;\n"
"	color: white;\n"
"	border-radius: 5px;\n"
"	font-size: 16px;\n"
"	font-weight: bold;\n"
"	margin: 10px;\n"
"	padding: 10px;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"	background-color: rgb(208, 103, 16);;\n"
"}\n"
"")
        icon3 = QIcon()
        icon3.addFile(u":/icons/reporte.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pb_reporte.setIcon(icon3)
        self.pb_reporte.setIconSize(QSize(20, 20))

        self.horizontalLayout_2.addWidget(self.pb_reporte)


        self.verticalLayout.addWidget(self.contenedor_botones)


        self.gridLayout_2.addLayout(self.verticalLayout, 0, 0, 1, 1)


        self.gridLayout.addWidget(self.contenedor, 0, 0, 1, 1)


        self.retranslateUi(huesped)

        QMetaObject.connectSlotsByName(huesped)
    # setupUi

    def retranslateUi(self, huesped):
        huesped.setWindowTitle(QCoreApplication.translate("huesped", u"Form", None))
        self.titulo.setText(QCoreApplication.translate("huesped", u"Hu\u00e9spedes", None))
        self.buscar_cedula.setPlaceholderText(QCoreApplication.translate("huesped", u"Buscar por Cedula", None))
        self.pb_buscar_cedula.setText(QCoreApplication.translate("huesped", u"Buscar", None))
        ___qtablewidgetitem = self.tabla_huesped.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("huesped", u"Cedula", None));
        ___qtablewidgetitem1 = self.tabla_huesped.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("huesped", u"Nombres", None));
        ___qtablewidgetitem2 = self.tabla_huesped.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("huesped", u"Apellidos", None));
        ___qtablewidgetitem3 = self.tabla_huesped.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("huesped", u"Telefono", None));
        ___qtablewidgetitem4 = self.tabla_huesped.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("huesped", u"Email", None));
        self.pb_actualizar.setText(QCoreApplication.translate("huesped", u"Actualizar", None))
        self.pb_agregar.setText(QCoreApplication.translate("huesped", u" A\u00f1adir", None))
        self.pb_editar.setText(QCoreApplication.translate("huesped", u" Editar", None))
        self.pb_eliminar.setText(QCoreApplication.translate("huesped", u" Eliminar", None))
        self.pb_reporte.setText(QCoreApplication.translate("huesped", u" Generar Reporte", None))
    # retranslateUi

