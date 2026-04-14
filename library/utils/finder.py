import os
import re
import sys
import logging

from library.utils.global_var import GlobalVars


class Finder:
    '''
    Class for the looking up the resources such as tests files, images and others files
    '''

    def test_finder(self, test_name):
        test_paths = []

        for item in test_name:
            # Verify if file ends with a .py
            if not item.endswith('.py'):
                item = item + '.py'

            for root, dirs, files in os.walk(GlobalVars.TEST_DIR.value):
                for file in files:
                    if re.search(item, file):
                        test_path = os.path.join(root, item)
                        t_path = test_path.split('/')
                        # print(t_path)
                        t_index = t_path.index('test_scripts')
                        t_path = t_path[t_index:]
                        test_p = os.path.join(*t_path)
                        # print('test_p', test_p)
                        
                        test_paths.append(test_p)
        if not test_paths:
            logging.error('No se encontro prueba, verificar escritura')
            sys.exit('Prueba no encontrada.')
                        
        return test_paths
    
    def file_finder(self, test_name, dir_path):
        test_path = ''
        # print('El archivo con la ruta: ', dir_path)
        for root, dirs, files in os.walk(dir_path):
            for file in files:
                if re.search(test_name, file):
                    test_path = os.path.join(root, test_name)
                    # print('Archivo encontrado', test_path)
                    # print(test_p)
                        

        if not test_path:
            logging.error('No se encontro el archivo')
            sys.exit('Archivo no encontrado, verifique')
                        
        return test_path
    
    def img_finder(self, test_name_img, img_path):
        test_img_paths = []
        img_path = os.path.join (img_path, test_name_img)
        # print(img_path)

        for root, dirs, files in os.walk(img_path):
            for file in files:
                if file.endswith('.png'):
                    ip = os.path.join(root, file)
                    # print('Archivo encontrado', ip)
                    test_img_paths.append(ip)

        if not test_img_paths:
            logging.error('No se encontraron los archivos img')
            # sys.exit('Archivo no encontrado, verifique')
                        
        return test_img_paths
    

# if __name__ == '__main__':
#     finder = Finder.file_finder('test_selenium', GlobalVars.TEST_APPROACH_DIR.value)