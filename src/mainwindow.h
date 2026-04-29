#pragma once

#include <QDateTime>
#include <QLabel>
#include <QLineEdit>
#include <QMainWindow>
#include <QPushButton>
#include <QTextEdit>
#include <QVector>

class MainWindow : public QMainWindow
{
    Q_OBJECT

public:
    explicit MainWindow(QWidget *parent = nullptr);
    ~MainWindow() override = default;

private slots:
    void saveSurvey();

private:
    void setupUi();
    void applyStyles();
    bool allFieldsFilled() const;
    QString buildResultText() const;

    QWidget *m_centralWidget { nullptr };
    QLabel *m_titleLabel { nullptr };
    QLabel *m_subtitleLabel { nullptr };
    QVector<QLabel *> m_questionLabels;
    QVector<QLineEdit *> m_answerFields;
    QPushButton *m_saveButton { nullptr };
    QTextEdit *m_statusBox { nullptr };
};
