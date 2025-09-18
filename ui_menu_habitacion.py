# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'menu_habitacionVhskgg.ui'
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

class Ui_habitacion(object):
    def setupUi(self, habitacion):
        if not habitacion.objectName():
            habitacion.setObjectName(u"habitacion")
        habitacion.resize(622, 500)
        habitacion.setStyleSheet(u"QWidget {\n"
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
"QPushButton::hover {\n"
"	background-color: #bbbbbb;\n"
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
"\n"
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
"QSpinBox::up-button {\n"
"	background-color:transparent\n"
"}\n"
"\n"
"QSpinBox::down-button {\n"
"	background-color:transparent\n"
"}\n"
"\n"
"QDoubleSpinBox {\n"
"	color: #1f1f1f;\n"
"	background-co"
                        "lor: #cccccc;\n"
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
"    border: 1px solid #121212;\n"
"	border-right: 1px solid #121212;\n"
"	border-radius: 0px;\n"
"	alternate-background-color: #bbbbbb;\n"
"}\n"
"\n"
"QHeaderView::section {\n"
"	background-color: #f0eeee;\n"
"	border: 1px solid #121212;\n"
"	border-top"
                        ": 0px solid #121212;\n"
"	border-left: 0px solid #121212;\n"
"	border-right: 1px solid #121212;\n"
"	color:  #1f1f1f;\n"
"	font-weight: bold;\n"
"	padding-top: 5px;\n"
"	padding-bottom: 5px;\n"
"}")
        self.gridLayout_2 = QGridLayout(habitacion)
        self.gridLayout_2.setSpacing(6)
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.gridLayout_2.setContentsMargins(0, 0, 0, 0)
        self.contenedor = QWidget(habitacion)
        self.contenedor.setObjectName(u"contenedor")
        self.gridLayout = QGridLayout(self.contenedor)
        self.gridLayout.setObjectName(u"gridLayout")
        self.contenedor_informacion = QVBoxLayout()
        self.contenedor_informacion.setObjectName(u"contenedor_informacion")
        self.titulo = QLabel(self.contenedor)
        self.titulo.setObjectName(u"titulo")
        self.titulo.setStyleSheet(u"margin-bottom: 10px")

        self.contenedor_informacion.addWidget(self.titulo, 0, Qt.AlignmentFlag.AlignHCenter)

        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.buscar_codigo = QLineEdit(self.contenedor)
        self.buscar_codigo.setObjectName(u"buscar_codigo")
        self.buscar_codigo.setMaximumSize(QSize(200, 16777215))

        self.horizontalLayout_2.addWidget(self.buscar_codigo)

        self.pb_buscar_codigo = QPushButton(self.contenedor)
        self.pb_buscar_codigo.setObjectName(u"pb_buscar_codigo")
        self.pb_buscar_codigo.setMaximumSize(QSize(1, 1))
        self.pb_buscar_codigo.setStyleSheet(u"background-color: transparent;\n"
"color: transparent;")

        self.horizontalLayout_2.addWidget(self.pb_buscar_codigo, 0, Qt.AlignmentFlag.AlignLeft)


        self.contenedor_informacion.addLayout(self.horizontalLayout_2)

        self.tabla_habitaciones = QTableWidget(self.contenedor)
        if (self.tabla_habitaciones.columnCount() < 6):
            self.tabla_habitaciones.setColumnCount(6)
        __qtablewidgetitem = QTableWidgetItem()
        self.tabla_habitaciones.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.tabla_habitaciones.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.tabla_habitaciones.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.tabla_habitaciones.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        __qtablewidgetitem4 = QTableWidgetItem()
        self.tabla_habitaciones.setHorizontalHeaderItem(4, __qtablewidgetitem4)
        __qtablewidgetitem5 = QTableWidgetItem()
        self.tabla_habitaciones.setHorizontalHeaderItem(5, __qtablewidgetitem5)
        self.tabla_habitaciones.setObjectName(u"tabla_habitaciones")
        self.tabla_habitaciones.setMaximumSize(QSize(16777215, 16777215))
        self.tabla_habitaciones.setFrameShape(QFrame.Shape.StyledPanel)
        self.tabla_habitaciones.setFrameShadow(QFrame.Shadow.Sunken)
        self.tabla_habitaciones.setLineWidth(1)
        self.tabla_habitaciones.setMidLineWidth(0)
        self.tabla_habitaciones.setAutoScroll(True)
        self.tabla_habitaciones.setEditTriggers(QAbstractItemView.EditTrigger.NoEditTriggers)
        self.tabla_habitaciones.setTabKeyNavigation(True)
        self.tabla_habitaciones.setProperty(u"showDropIndicator", True)
        self.tabla_habitaciones.setDragEnabled(False)
        self.tabla_habitaciones.setDragDropOverwriteMode(True)
        self.tabla_habitaciones.setAlternatingRowColors(True)
        self.tabla_habitaciones.setSelectionMode(QAbstractItemView.SelectionMode.NoSelection)
        self.tabla_habitaciones.setTextElideMode(Qt.TextElideMode.ElideRight)
        self.tabla_habitaciones.setShowGrid(True)
        self.tabla_habitaciones.setGridStyle(Qt.PenStyle.SolidLine)
        self.tabla_habitaciones.setSortingEnabled(False)
        self.tabla_habitaciones.setWordWrap(False)
        self.tabla_habitaciones.setCornerButtonEnabled(False)
        self.tabla_habitaciones.horizontalHeader().setVisible(True)
        self.tabla_habitaciones.horizontalHeader().setCascadingSectionResizes(False)
        self.tabla_habitaciones.horizontalHeader().setHighlightSections(True)
        self.tabla_habitaciones.horizontalHeader().setProperty(u"showSortIndicator", False)
        self.tabla_habitaciones.horizontalHeader().setStretchLastSection(True)
        self.tabla_habitaciones.verticalHeader().setVisible(False)
        self.tabla_habitaciones.verticalHeader().setCascadingSectionResizes(False)
        self.tabla_habitaciones.verticalHeader().setHighlightSections(True)
        self.tabla_habitaciones.verticalHeader().setProperty(u"showSortIndicator", False)
        self.tabla_habitaciones.verticalHeader().setStretchLastSection(False)

        self.contenedor_informacion.addWidget(self.tabla_habitaciones)

        self.pb_actualizar = QPushButton(self.contenedor)
        self.pb_actualizar.setObjectName(u"pb_actualizar")
        self.pb_actualizar.setMaximumSize(QSize(1, 1))
        self.pb_actualizar.setStyleSheet(u"background-color: transparent;\n"
"color: transparent;")

        self.contenedor_informacion.addWidget(self.pb_actualizar)


        self.gridLayout.addLayout(self.contenedor_informacion, 0, 0, 1, 1)

        self.contenedor_botones = QWidget(self.contenedor)
        self.contenedor_botones.setObjectName(u"contenedor_botones")
        self.contenedor_botones.setMinimumSize(QSize(0, 0))
        self.contenedor_botones.setStyleSheet(u"QWidget {\n"
"	background-color: transparent;\n"
"}\n"
"\n"
"QPushButton::hover {\n"
"	background-color: #bbbbbb;\n"
"}")
        self.horizontalLayout = QHBoxLayout(self.contenedor_botones)
        self.horizontalLayout.setSpacing(0)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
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
"}")
        icon = QIcon()
        icon.addFile(u":/icons/anadirw.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pb_agregar.setIcon(icon)
        self.pb_agregar.setIconSize(QSize(20, 20))

        self.horizontalLayout.addWidget(self.pb_agregar, 0, Qt.AlignmentFlag.AlignHCenter)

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
"}")
        icon1 = QIcon()
        icon1.addFile(u":/icons/editarw.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pb_editar.setIcon(icon1)
        self.pb_editar.setIconSize(QSize(20, 20))

        self.horizontalLayout.addWidget(self.pb_editar, 0, Qt.AlignmentFlag.AlignHCenter)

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
"}")
        icon2 = QIcon()
        icon2.addFile(u":/icons/eliminarw.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pb_eliminar.setIcon(icon2)
        self.pb_eliminar.setIconSize(QSize(20, 20))

        self.horizontalLayout.addWidget(self.pb_eliminar, 0, Qt.AlignmentFlag.AlignHCenter)

        self.pd_reporte = QPushButton(self.contenedor_botones)
        self.pd_reporte.setObjectName(u"pd_reporte")
        font = QFont()
        font.setBold(True)
        self.pd_reporte.setFont(font)
        self.pd_reporte.setStyleSheet(u"QPushButton {\n"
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
"}")
        icon3 = QIcon()
        icon3.addFile(u":/icons/reporte.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.pd_reporte.setIcon(icon3)
        self.pd_reporte.setIconSize(QSize(20, 20))

        self.horizontalLayout.addWidget(self.pd_reporte)


        self.gridLayout.addWidget(self.contenedor_botones, 1, 0, 1, 1)


        self.gridLayout_2.addWidget(self.contenedor, 0, 0, 1, 1)


        self.retranslateUi(habitacion)

        QMetaObject.connectSlotsByName(habitacion)
    # setupUi

    def retranslateUi(self, habitacion):
        habitacion.setWindowTitle(QCoreApplication.translate("habitacion", u"Form", None))
        self.titulo.setText(QCoreApplication.translate("habitacion", u"Habitaciones", None))
        self.buscar_codigo.setPlaceholderText(QCoreApplication.translate("habitacion", u"Buscar por Codigo", None))
        self.pb_buscar_codigo.setText(QCoreApplication.translate("habitacion", u"Buscar", None))
        ___qtablewidgetitem = self.tabla_habitaciones.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("habitacion", u"Codigo", None));
        ___qtablewidgetitem1 = self.tabla_habitaciones.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("habitacion", u"Estado", None));
        ___qtablewidgetitem2 = self.tabla_habitaciones.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("habitacion", u"Capacidad", None));
        ___qtablewidgetitem3 = self.tabla_habitaciones.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("habitacion", u"Precio x Noche", None));
        ___qtablewidgetitem4 = self.tabla_habitaciones.horizontalHeaderItem(4)
        ___qtablewidgetitem4.setText(QCoreApplication.translate("habitacion", u"Tipo", None));
        ___qtablewidgetitem5 = self.tabla_habitaciones.horizontalHeaderItem(5)
        ___qtablewidgetitem5.setText(QCoreApplication.translate("habitacion", u"Descripcion", None));
        self.pb_actualizar.setText(QCoreApplication.translate("habitacion", u"Actualizar", None))
#if QT_CONFIG(accessibility)
        self.pb_agregar.setAccessibleName("")
#endif // QT_CONFIG(accessibility)
        self.pb_agregar.setText(QCoreApplication.translate("habitacion", u" A\u00f1adir", None))
        self.pb_editar.setText(QCoreApplication.translate("habitacion", u" Editar", None))
        self.pb_eliminar.setText(QCoreApplication.translate("habitacion", u" Eliminar", None))
        self.pd_reporte.setText(QCoreApplication.translate("habitacion", u" Generar Reporte", None))
    # retranslateUi

