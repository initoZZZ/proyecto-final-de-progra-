import joblib
import pandas as pd
import os

class ModeloFarming:
    def __init__(self):
        # Obtenemos la ruta absoluta de la carpeta actual para encontrar los archivos .pkl
        current_dir = os.path.dirname(os.path.abspath(__file__))
        model_path = os.path.join(current_dir, 'modelo_random_forest.pkl')
        scaler_path = os.path.join(current_dir, 'escalador.pkl')

        # Cargamos el cerebro (modelo) y la herramienta (scaler)
        self.model = joblib.load(model_path)
        self.scaler = joblib.load(scaler_path)

    def predecir(self, datos_entrada):
        """
        datos_entrada: Lista con [N, P, K, temperature, humidity, ph, rainfall]
        Retorna: El nombre del cultivo predicho
        """
        # Convertir lista a DataFrame con los nombres de columnas correctos (importante para warnings)
        # Asegúrate de poner TODAS las columnas numéricas que usaste en el entrenamiento
        # Nota: Ajusta esta lista si usaste más columnas en X
        cols = ['N', 'P', 'K', 'temperature', 'humidity', 'ph', 'rainfall', 
                'soil_moisture', 'soil_type', 'sunlight_exposure', 'wind_speed', 
                'co2_concentration', 'organic_matter', 'irrigation_frequency', 
                'crop_density', 'pest_pressure', 'fertilizer_usage', 'growth_stage', 
                'urban_area_proximity', 'water_source_type', 'frost_risk', 'water_usage_efficiency']
        
        # Para simplificar la demo, asumiremos que el usuario llena las principales 
        # y rellenamos el resto con 0 o promedios si no queremos hacer un formulario de 20 campos.
        # PERO, para hacerlo bien, el modelo necesita todo. 
        # Haremos un DataFrame con los datos recibidos.
        
        df_input = pd.DataFrame([datos_entrada], columns=cols)

        # Escalar los datos
        datos_escalados = self.scaler.transform(df_input)

        # Predecir
        prediccion = self.model.predict(datos_escalados)
        return prediccion[0]