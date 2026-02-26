# models.py
import os
import numpy as np
import pickle

# Try to locate model files relative to this file first
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def try_load(path_candidates):
    """Return loaded object for the first existing candidate path, else None."""
    for p in path_candidates:
        if os.path.exists(p):
            return pickle.load(open(p, 'rb'))
    return None

# Provide your absolute Windows paths as fallbacks (update as needed)
rf = try_load([
    os.path.join(BASE_DIR, "random_forest_model.pkl"),
    r"C:\Users\BHARGAV\Music\FRONTEND\random_forest_model.pkl"
])
svm = try_load([
    os.path.join(BASE_DIR, "SVM_model.pkl"),
    r"C:\Users\BHARGAV\Music\FRONTEND\SVM_model.pkl"
])
xgb = try_load([
    os.path.join(BASE_DIR, "XGBoost.pkl"),
    r"C:\Users\BHARGAV\Music\FRONTEND\XGBoost.pkl"
])

# load scaler and label encoder if available
scaler = try_load([os.path.join(BASE_DIR, "scaler.pkl"), r"C:\Users\BHARGAV\Music\FRONTEND\scaler.pkl"])
label_encoder = try_load([os.path.join(BASE_DIR, "label_encoder.pkl"), r"C:\Users\BHARGAV\Music\FRONTEND\label_encoder.pkl"])

# fallback list if you do not have label_encoder saved (less reliable)
fallback_crop_labels = ['10:10:10 NPK' '10:26:26 NPK' '12:32:16 NPK' '13:32:26 NPK'
 '18:46:00 NPK' '19:19:19 NPK' '20:20:20 NPK' '50:26:26 NPK'
 'Ammonium Sulphate' 'Chilated Micronutrient' 'DAP' 'Ferrous Sulphate'
 'Hydrated Lime' 'MOP' 'Magnesium Sulphate' 'SSP' 'Sulphur' 'Urea'
 'White Potash']

def predict(lst, algo='rf'):
    """
    lst: list of 7 numeric features [N, P, K, temperature, humidity, ph, rainfall]
    algo: 'rf' | 'svm' | 'xgb'
    Returns: predicted crop name (string)
    """
    # Encode string columns to numeric before passing to model
    # Soil_color is at index 0, Crop is at index 7
    soil_color_map = {
        'black': 0, 'dark brown': 1, 'light brown': 2,
        'medium brown': 3, 'red': 4, 'reddish brown': 6
    }
    crop_map = {
        'cotton': 0, 'ginger': 1, 'gram': 2, 'grapes': 3,
        'groundnut': 4, 'jowar': 5, 'maize': 6, 'masoor': 7,
        'moong': 8, 'rice': 9, 'soybean': 10, 'sugarcane': 11,
        'tur': 12, 'turmeric': 13, 'urad': 14, 'wheat': 15
    }

    # Convert Soil_color (index 0) and Crop (index 7) to numeric
    lst = list(lst)
    lst[0] = soil_color_map.get(str(lst[0]).strip().lower(), -1)
    lst[7] = crop_map.get(str(lst[7]).strip().lower(), -1)

    # convert to 2D numpy array of floats
    test = np.array(lst, dtype=float).reshape(1, -1)

    # If scaler exists, apply same transform used during training
    if scaler is not None:
        try:
            test = scaler.transform(test)
        except Exception as e:
            # If transform fails, raise a clear error for debugging
            raise ValueError(f"Scaler failed to transform input. Error: {e}")

    # choose model
    if algo == 'rf':
        model = rf
    elif algo == 'xgb':
        model = xgb
    else:
        model = svm

    if model is None:
        raise ValueError("Requested model is not loaded. Check model file paths.")

    # predict
    pred = model.predict(test)  # numeric label or string label depending on how model was trained

    # If label_encoder available and pred looks numeric, inverse transform
    try:
        # pred may be e.g. array([3]) or array(['rice'], dtype=object)
        if label_encoder is not None:
            # ensure integer dtype when possible
            if np.issubdtype(pred.dtype, np.integer) or pred.dtype == object and str(pred[0]).isdigit():
                pred_int = pred.astype(int)
                crop_name = label_encoder.inverse_transform(pred_int)[0]
            else:
                # if predict returns encoded ints as floats, cast
                try:
                    pred_int = pred.astype(int)
                    crop_name = label_encoder.inverse_transform(pred_int)[0]
                except Exception:
                    # maybe model already returns string labels
                    crop_name = str(pred[0])
        else:
            # No label encoder: if model returns string, use it; otherwise map via fallback list
            if isinstance(pred[0], str):
                crop_name = pred[0]
            else:
                idx = int(pred[0])
                crop_name = fallback_crop_labels[idx] if idx < len(fallback_crop_labels) else str(pred[0])
    except Exception as e:
        # last-resort fallback
        try:
            crop_name = str(pred[0])
        except:
            raise ValueError(f"Failed to decode prediction. Raw pred: {pred}; Error: {e}")

    return crop_name
