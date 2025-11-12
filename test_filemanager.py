import os
import shutil

def test_mkdir():
	#Тест для функции с побочным эффектом
	os.mkdir('folder_mk')
	assert os.listdir()
	os.rmdir('folder_mk')

def test_rename_dir():
    #Создание и переименование папки. В конце удаление.
    os.mkdir('folder_mk')
    os.rename('folder_mk','folder_ren')
    assert os.listdir()
    os.rmdir('folder_ren')

def test_copydir():
    #(Дополнительно*) так же попробовать написать тесты для
    #"грязных" функций, например копирования файла/папки
    os.mkdir('folder')
    dir_to_copy = 'folder'
        input('Введите имя папки/файла, для которого нужно создать копию (folder или file.txt): ')
    if not os.path.exists(dir_to_copy):
        print('Папка или файл: ', dir_to_copy, ', не существует. Операция не может быть выполнена.')
    else:
        if os.path.isdir(dir_to_copy):
            copy_name = input('Введите новое имя для копии папки, без использования символов [<>/?*"|]: ')
            shutil.copytree(dir_to_copy, copy_name)
            print('Папка: ', dir_to_copy, ', была успешно скопирована.', copy_name)
        elif os.path.isfile(dir_to_copy):
            copy_name = input('Введите новое имя для копии файла, без использования символов [<>/?*"|]: ')
            shutil.copy(dir_to_copy, copy_name)
            print('Файл: ', dir_to_copy, ', был успешно скопирована.', copy_name)
    os.rmdir('folder')