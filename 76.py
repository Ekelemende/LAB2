import requests
import matplotlib.pyplot as plt

try:
    table = requests.get("https://raw.githubusercontent.com/dm-fedorov/python_basic/master/data/opendata.stat").text

    count = 0
    sum = 0
    x_coords = []
    y_coords = []

    for line in table.split('\n'):

        line = line.split(',')

        if line[0] == 'Средняя пенсия' and line[1] == 'Забайкальский край' and '2018' in line[2]:

            count += 1
            sum += int(line[3])
            x_coords.append(int(line[2][5:7]))
            y_coords.append(int(line[3]))

    print(sum/count)

    plt.plot(x_coords, y_coords)
    plt.title('Изменение пенсии за 2018 год в Забайкальском крае')
    plt.xlabel('месяц')
    plt.ylabel('средняя пенсия, руб')
    plt.show()
except Exception as error:
    print('Ошибка: ', error)



