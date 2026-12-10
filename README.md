# Промежуточная работа: разработка ассистента на базе нейронных сетей

## Что реализовано
1. **Классификация текста (AI vs Human)** Нейронная сеть(LSTM) на PyTorch, которая определяет, написан ли текст человеком или ИИ
2. **Распознавание рукописных символов** Сверточная сеть(CNN) для распознавания цифр(MNIST) и математических знаков +, - (HASYv2)
3. **Ассистент** Ноутбук 04_assistant.ipynb, который демонстрирует выбор модуля и работу с изображениями

## Результаты
- Точность классификации текста **~98%**(на тестовой выборке)
- Точность распознавания цифр: **97.87%**
- Точность распознавания знаков + и - **~100%**

## Данные(Data)
Для запуска ноутбуков скачайте данные и положите их в папку data:
- **AI vs Human text** [Ссылка на Kaggle](https://www.kaggle.com/datasets/shanegerami/ai-vs-human-text)(файл AI_Human.csv)
- **HASYv2**[Ссылка на Kaggle](https://www.kaggle.com/datasets/guru001/hasyv2)(распаковать так, чтобы была папка hasy-data и файлы csv)
- **MNIST**скачается автоматически при запуске ноутбука 03_mnist_cnn.ipynb(через torchvision)

## Установка и запуск
python -m venv .venv
source .venv/bin/activate   #Для Windows .venv\Scripts\activate
pip install -r requirements.txt
jupyter notebook