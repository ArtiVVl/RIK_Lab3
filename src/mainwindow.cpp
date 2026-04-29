#include "mainwindow.h"

#include <QCoreApplication>
#include <QDir>
#include <QFile>
#include <QHBoxLayout>
#include <QMessageBox>
#include <QStandardPaths>
#include <QTextStream>
#include <QTextCursor>
#include <QVBoxLayout>

MainWindow::MainWindow(QWidget *parent)
    : QMainWindow(parent)
{
    setupUi();
    applyStyles();
}

void MainWindow::setupUi()
{
    setWindowTitle(QStringLiteral("Форма опитування"));
    resize(760, 560);

    m_centralWidget = new QWidget(this);
    setCentralWidget(m_centralWidget);

    auto *mainLayout = new QVBoxLayout(m_centralWidget);
    mainLayout->setContentsMargins(28, 28, 28, 28);
    mainLayout->setSpacing(14);

    m_titleLabel = new QLabel(QStringLiteral("Опитування користувача"), this);
    m_subtitleLabel = new QLabel(
        QStringLiteral("Дайте короткі відповіді на питання нижче. Після цього натисніть \"Зберегти\"."),
        this);

    m_titleLabel->setObjectName(QStringLiteral("title"));
    m_subtitleLabel->setObjectName(QStringLiteral("subtitle"));
    m_subtitleLabel->setWordWrap(true);

    mainLayout->addWidget(m_titleLabel);
    mainLayout->addWidget(m_subtitleLabel);

    const QStringList questions = {
        QStringLiteral("1. Ваше ім'я:"),
        QStringLiteral("2. Ваша спеціальність/група:"),
        QStringLiteral("3. Який предмет вам подобається найбільше і чому?"),
        QStringLiteral("4. Які технології ви хочете вивчити найближчим часом?")
    };

    for (const QString &question : questions) {
        auto *questionLabel = new QLabel(question, this);
        auto *answerField = new QLineEdit(this);
        answerField->setPlaceholderText(QStringLiteral("Введіть вашу відповідь..."));
        questionLabel->setObjectName(QStringLiteral("question"));
        answerField->setObjectName(QStringLiteral("answerField"));
        answerField->setMinimumHeight(38);

        m_questionLabels.push_back(questionLabel);
        m_answerFields.push_back(answerField);

        mainLayout->addWidget(questionLabel);
        mainLayout->addWidget(answerField);
    }

    auto *buttonLayout = new QHBoxLayout;
    buttonLayout->addStretch();
    m_saveButton = new QPushButton(QStringLiteral("Зберегти відповіді"), this);
    m_saveButton->setMinimumHeight(42);
    m_saveButton->setCursor(Qt::PointingHandCursor);
    m_saveButton->setObjectName(QStringLiteral("saveButton"));
    buttonLayout->addWidget(m_saveButton);
    mainLayout->addLayout(buttonLayout);

    m_statusBox = new QTextEdit(this);
    m_statusBox->setReadOnly(true);
    m_statusBox->setPlaceholderText(QStringLiteral("Тут з'явиться статус збереження..."));
    m_statusBox->setObjectName(QStringLiteral("statusBox"));
    m_statusBox->setMinimumHeight(120);
    mainLayout->addWidget(m_statusBox);

    connect(m_saveButton, &QPushButton::clicked, this, &MainWindow::saveSurvey);
}

void MainWindow::applyStyles()
{
    setStyleSheet(QStringLiteral(R"(
        QMainWindow {
            background: #eef5ff;
        }
        QLabel#title {
            color: #0d47a1;
            font-size: 28px;
            font-weight: 700;
        }
        QLabel#subtitle {
            color: #225dbe;
            font-size: 14px;
        }
        QLabel#question {
            color: #0b3d91;
            font-size: 14px;
            font-weight: 600;
            margin-top: 6px;
        }
        QLineEdit#answerField {
            background: #ffffff;
            border: 1px solid #9ec3ff;
            border-radius: 8px;
            padding: 8px 10px;
            color: #0b2d66;
            font-size: 14px;
        }
        QLineEdit#answerField:focus {
            border: 2px solid #2e74ff;
        }
        QPushButton#saveButton {
            background: #1f6bff;
            color: white;
            border: none;
            border-radius: 9px;
            padding: 8px 18px;
            font-size: 14px;
            font-weight: 600;
        }
        QPushButton#saveButton:hover {
            background: #165be4;
        }
        QPushButton#saveButton:pressed {
            background: #1249bb;
        }
        QTextEdit#statusBox {
            background: #ffffff;
            border: 1px solid #a8c7ff;
            border-radius: 8px;
            color: #103b82;
            font-size: 13px;
            padding: 6px;
        }
    )"));
}

bool MainWindow::allFieldsFilled() const
{
    for (const QLineEdit *field : m_answerFields) {
        if (field->text().trimmed().isEmpty()) {
            return false;
        }
    }
    return true;
}

QString MainWindow::buildResultText() const
{
    const QString now = QDateTime::currentDateTime().toString(QStringLiteral("yyyy-MM-dd HH:mm:ss"));

    QString result;
    QTextStream out(&result);
    out << "=== Запис опитування ===\n";
    out << "Збережено: " << now << "\n";
    out << "----------------------------------\n";

    for (int i = 0; i < m_questionLabels.size(); ++i) {
        out << m_questionLabels[i]->text() << "\n";
        out << "Відповідь: " << m_answerFields[i]->text().trimmed() << "\n\n";
    }

    return result;
}

void MainWindow::saveSurvey()
{
    if (!allFieldsFilled()) {
        m_statusBox->append(QStringLiteral("Помилка: заповніть усі поля перед збереженням."));
        m_statusBox->moveCursor(QTextCursor::End);
        m_statusBox->ensureCursorVisible();
        QMessageBox::warning(this,
                             QStringLiteral("Неповні дані"),
                             QStringLiteral("Будь ласка, заповніть усі поля перед збереженням."));
        return;
    }

    QString targetDir = QStandardPaths::writableLocation(QStandardPaths::DocumentsLocation);
    if (targetDir.isEmpty()) {
        targetDir = QCoreApplication::applicationDirPath();
    }

    QDir dir(targetDir);
    const QString folderName = QStringLiteral("SurveyResults");
    if (!dir.exists(folderName)) {
        dir.mkdir(folderName);
    }

    const QString outputPath = dir.filePath(folderName + QStringLiteral("/survey_answers.txt"));
    QFile file(outputPath);
    if (!file.open(QIODevice::Append | QIODevice::Text)) {
        m_statusBox->append(QStringLiteral("Помилка: не вдалося відкрити файл для збереження:\n%1").arg(outputPath));
        m_statusBox->moveCursor(QTextCursor::End);
        m_statusBox->ensureCursorVisible();
        QMessageBox::critical(this,
                              QStringLiteral("Помилка"),
                              QStringLiteral("Не вдалося відкрити файл для збереження:\n%1").arg(outputPath));
        return;
    }

    QTextStream fileOut(&file);
    const QString savedText = buildResultText();
    fileOut << savedText;
    fileOut << "\n";
    file.close();

    m_statusBox->append(QStringLiteral("Успіх: відповіді збережено у файл:\n%1").arg(outputPath));
    m_statusBox->moveCursor(QTextCursor::End);
    m_statusBox->ensureCursorVisible();
}
