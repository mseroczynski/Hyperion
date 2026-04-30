#!/usr/bin/env python3
"""
🔧 ENVIRONMENT AND DEPENDENCY CONFIGURATION
Centralized configuration for Mac M4 with Metal/MPS and dependency validation
"""

import os
import sys
import warnings
import logging
import multiprocessing as mp
from typing import Dict, List, Any, Optional, Tuple

# Basic Mac config BEFORE anything else
warnings.filterwarnings('ignore')

# Configure environment variables for Mac optimization
os.environ['OBJC_DISABLE_INITIALIZE_FORK_SAFETY'] = 'YES'
os.environ['OMP_NUM_THREADS'] = '4'
os.environ['MKL_NUM_THREADS'] = '4'
os.environ['NUMBA_NUM_THREADS'] = '4'
os.environ['JOBLIB_START_METHOD'] = 'spawn'
os.environ['PYTORCH_MPS_HIGH_WATERMARK_RATIO'] = '0.0'  # Allow unlimited MPS memory

# Setup logger
logger = logging.getLogger(__name__)

# Global flags for available libraries
PYTORCH_AVAILABLE = False
XGBOOST_AVAILABLE = False
LIGHTGBM_AVAILABLE = False
CATBOOST_AVAILABLE = False
OPTUNA_AVAILABLE = False
FLAML_AVAILABLE = False
RAY_AVAILABLE = False
HYPERION_MODELS_AVAILABLE = False
DIGA_AVAILABLE = False
SKLEARN_SEARCH_AVAILABLE = False
FINANCIAL_HYPEROPT_AVAILABLE = False

# Device configuration
DEVICE = None

def check_and_import_dependencies() -> Dict[str, bool]:
    """
    Verify and import all project dependencies
    Returns: Dict with status of each library
    """
    global PYTORCH_AVAILABLE, XGBOOST_AVAILABLE, LIGHTGBM_AVAILABLE
    global CATBOOST_AVAILABLE, OPTUNA_AVAILABLE, FLAML_AVAILABLE
    global RAY_AVAILABLE, HYPERION_MODELS_AVAILABLE, DIGA_AVAILABLE
    global SKLEARN_SEARCH_AVAILABLE, FINANCIAL_HYPEROPT_AVAILABLE, DEVICE
    
    dependency_status = {}
    
    # PyTorch imports
    try:
        import torch
        import torch.nn as nn
        import torch.optim as optim
        from torch.utils.data import DataLoader, TensorDataset
        PYTORCH_AVAILABLE = True
        dependency_status['pytorch'] = True
        
        # Configure device for Mac M4 with MPS
        if torch.backends.mps.is_available():
            DEVICE = torch.device("mps")
            print("🚀 PyTorch: USING Metal Performance Shaders (MPS) - Mac M4 OPTIMIZED!")
            # Verify MPS works correctly
            test_tensor = torch.tensor([1.0, 2.0]).to(torch.device("mps"))
            print(f"✅ MPS Test successful: {test_tensor}")
        elif torch.cuda.is_available():
            DEVICE = torch.device("cuda")
            print("🚀 PyTorch: Using CUDA")
        else:
            DEVICE = torch.device("cpu")
            print("ℹ️ PyTorch: Using CPU")

        print(f"✅ PyTorch loaded successfully - Device: {DEVICE}")

    except ImportError as e:
        PYTORCH_AVAILABLE = False
        DEVICE = None
        dependency_status['pytorch'] = False
        print(f"❌ PyTorch not available: {e}")
    
    # XGBoost imports
    try:
        import xgboost as xgb
        XGBOOST_AVAILABLE = True
        dependency_status['xgboost'] = True
        print("✅ XGBoost loaded successfully")
    except ImportError as e:
        XGBOOST_AVAILABLE = False
        dependency_status['xgboost'] = False
        print(f"❌ XGBoost not available: {e}")

    # LightGBM imports
    try:
        import lightgbm as lgb
        LIGHTGBM_AVAILABLE = True
        dependency_status['lightgbm'] = True
        print("✅ LightGBM loaded successfully")
    except ImportError as e:
        LIGHTGBM_AVAILABLE = False
        dependency_status['lightgbm'] = False
        print(f"❌ LightGBM not available: {e}")

    # CatBoost imports
    try:
        from catboost import CatBoostRegressor
        CATBOOST_AVAILABLE = True
        dependency_status['catboost'] = True
        print("✅ CatBoost loaded successfully")
    except ImportError as e:
        CATBOOST_AVAILABLE = False
        dependency_status['catboost'] = False
        print(f"❌ CatBoost not available: {e}")

    # Optuna imports
    try:
        import optuna
        from optuna.samplers import TPESampler
        OPTUNA_AVAILABLE = True
        dependency_status['optuna'] = True
        print("✅ Optuna loaded successfully")
    except ImportError as e:
        OPTUNA_AVAILABLE = False
        dependency_status['optuna'] = False
        print(f"❌ Optuna not available: {e}")

    # FLAML imports
    try:
        from flaml import AutoML
        FLAML_AVAILABLE = True
        dependency_status['flaml'] = True
        print("✅ FLAML loaded successfully")
    except ImportError as e:
        FLAML_AVAILABLE = False
        dependency_status['flaml'] = False
        print(f"❌ FLAML not available: {e}")

    # Ray imports
    try:
        import ray
        from ray import tune
        from ray.tune.schedulers import ASHAScheduler
        RAY_AVAILABLE = True
        dependency_status['ray'] = True
        print("✅ Ray loaded successfully")
    except ImportError as e:
        RAY_AVAILABLE = False
        dependency_status['ray'] = False
        print(f"❌ Ray not available: {e}")

    # Sklearn search imports
    try:
        from sklearn.model_selection import RandomizedSearchCV, GridSearchCV
        from scipy.stats import randint, uniform
        SKLEARN_SEARCH_AVAILABLE = True
        dependency_status['sklearn_search'] = True
        print("✅ Sklearn search loaded successfully")
    except ImportError as e:
        SKLEARN_SEARCH_AVAILABLE = False
        dependency_status['sklearn_search'] = False
        print(f"❌ Sklearn search not available: {e}")

    # Hyperion3 models imports - Verify each individually
    hyperion_models_status = {}
    hyperion_models_count = 0
    
    # PatchTST
    try:
        from hyperion3.models.transformers.patchtst import PatchTST
        hyperion_models_status['patchtst'] = True
        hyperion_models_count += 1
        print("✅ PatchTST loaded successfully")
    except ImportError as e:
        hyperion_models_status['patchtst'] = False
        print(f"⚠️ PatchTST not available: {e}")

    # TFT
    try:
        from hyperion3.models.transformers.tft import TFTCryptoPredictor
        hyperion_models_status['tft'] = True
        hyperion_models_count += 1
        print("✅ TFT loaded successfully")
    except ImportError as e:
        hyperion_models_status['tft'] = False
        print(f"⚠️ TFT not available: {e}")

    # Rainbow DQN
    try:
        from hyperion3.models.rl_agents.rainbow_dqn import RainbowTradingAgent
        hyperion_models_status['rainbow_dqn'] = True
        hyperion_models_count += 1
        print("✅ RainbowDQN loaded successfully")
    except ImportError as e:
        hyperion_models_status['rainbow_dqn'] = False
        print(f"⚠️ RainbowDQN not available: {e}")

    # SAC
    try:
        from hyperion3.models.rl_agents.sac import SACTradingAgent
        hyperion_models_status['sac'] = True
        hyperion_models_count += 1
        print("✅ SAC loaded successfully")
    except ImportError as e:
        hyperion_models_status['sac'] = False
        print(f"⚠️ SAC not available: {e}")

    # TD3
    try:
        from hyperion3.models.rl_agents.td3 import TD3TradingAgent
        hyperion_models_status['td3'] = True
        hyperion_models_count += 1
        print("✅ TD3 loaded successfully")
    except ImportError as e:
        hyperion_models_status['td3'] = False
        print(f"⚠️ TD3 not available: {e}")

    # Ensemble Agent - Re-enabled with robust import handling
    try:
        from hyperion3.models.rl_agents.ensemble_agent import EnsembleAgent
        hyperion_models_status['ensemble_agent'] = True
        hyperion_models_count += 1
        print("✅ EnsembleAgent available")
    except ImportError as e:
        hyperion_models_status['ensemble_agent'] = False
        print(f"⚠️ EnsembleAgent not available: {e}")

    # Determine overall status
    HYPERION_MODELS_AVAILABLE = hyperion_models_count > 0
    dependency_status['hyperion_models'] = HYPERION_MODELS_AVAILABLE
    dependency_status['hyperion_models_detail'] = hyperion_models_status

    if HYPERION_MODELS_AVAILABLE:
        print(f"🚀 Hyperion3 advanced models: {hyperion_models_count}/6 loaded successfully")
    else:
        print("⚠️ No Hyperion3 advanced model available")
    
    # DiGA imports
    try:
        script_dir = os.path.dirname(os.path.abspath(__file__))
        advanced_models_path = os.path.join(script_dir, '..', 'advanced models')
        
        if advanced_models_path not in sys.path:
            sys.path.insert(0, advanced_models_path)
        
        from diga import DiffusionGuidedAgent
        DIGA_AVAILABLE = True
        dependency_status['diga'] = True
        print(f"🌟 DiGA (Diffusion Guided Agent) loaded successfully from {advanced_models_path}!")
    except ImportError as e:
        DIGA_AVAILABLE = False
        dependency_status['diga'] = False
        print(f"⚠️ DiGA not available: {e}")

    # Financial hyperopt imports
    try:
        from financial_hyperopt import FinancialHyperparameterOptimizer, get_financial_baseline_params
        FINANCIAL_HYPEROPT_AVAILABLE = True
        dependency_status['financial_hyperopt'] = True
        print("🎯 Specialized financial optimizer loaded successfully!")
    except ImportError as e:
        FINANCIAL_HYPEROPT_AVAILABLE = False
        dependency_status['financial_hyperopt'] = False
        print(f"⚠️ Financial optimizer not available: {e}")

    print("🔧 Mac configuration applied")
    return dependency_status

def configure_gpu_for_models() -> Dict[str, Any]:
    """
    Configure GPU/Metal for different libraries
    Returns: Dict with optimized configuration for each framework
    """
    gpu_config = {
        'pytorch_device': DEVICE,
        'xgboost_params': {},
        'lightgbm_params': {},
        'catboost_params': {}
    }
    
    # XGBoost: use all cores for Mac M4
    gpu_config['xgboost_params'] = {
        'tree_method': 'hist',  # Faster on Mac
        'n_jobs': 8,  # Use all M4 cores
        'subsample': 0.8,
        'colsample_bytree': 0.8
    }

    # LightGBM: optimized for Mac M4
    gpu_config['lightgbm_params'] = {
        'device': 'cpu',
        'num_threads': 8,  # All cores
        'force_row_wise': True,  # Better for Mac
        'verbose': -1
    }

    # CatBoost: max performance on Mac M4
    gpu_config['catboost_params'] = {
        'task_type': 'CPU',
        'thread_count': 8,  # All cores
        'bootstrap_type': 'Bernoulli',  # Faster
        'od_type': 'Iter',
        'od_wait': 20
    }

    print(f"🔧 GPU Config: PyTorch device = {gpu_config['pytorch_device']}")
    print(f"🔧 Using 8 cores for XGBoost, LightGBM and CatBoost")

    return gpu_config

def get_optimal_sklearn_params() -> Dict[str, Any]:
    """
    Optimized sklearn parameters - LESS conservative for better R²
    Returns: Dict with optimized parameters
    """
    return {
        'n_jobs': 4,
        'random_state': 42,
        # Less conservative parameters for Random Forest
        'rf_n_estimators': 100,    # Increased
        'rf_max_depth': 12,        # Less limited
        'rf_min_samples_split': 5,  # Reduced
        'rf_min_samples_leaf': 2,   # Reduced
        # More conservative parameters for XGBoost/LightGBM
        'xgb_n_estimators': 50,    # Reduced to avoid overfitting
        'xgb_max_depth': 4,        # Shallower
        'xgb_learning_rate': 0.05, # More conservative
        'xgb_subsample': 0.7,      # More restrictive for regularization
        'xgb_colsample_bytree': 0.7,
        # Stronger regularization
        'xgb_reg_alpha': 0.1,      # Increased
        'xgb_reg_lambda': 0.1      # Increased
    }

def configure_multiprocessing_for_mac() -> Dict[str, int]:
    """
    Configure multiprocessing for Mac
    Returns: Dict with cores and processes configuration
    """
    cpu_count = mp.cpu_count() if mp.cpu_count() else 8
    return {
        'total_cores': cpu_count,
        'physical_cores': cpu_count // 2,
        'sklearn_jobs': 4,
        'search_cv_jobs': 2,
        'optuna_jobs': 1,
        'preprocessing_jobs': 4
    }

def validate_environment_and_dependencies() -> List[str]:
    """
    Validate environment and dependencies before training
    Returns: List of issues found
    """
    validation_issues = []

    # Verify PyTorch and MPS
    if PYTORCH_AVAILABLE:
        try:
            import torch
            if not torch.backends.mps.is_available():
                validation_issues.append("⚠️ MPS not available - using CPU for PyTorch")
            else:
                print("✅ PyTorch with MPS available")
        except Exception as e:
            validation_issues.append(f"❌ PyTorch error: {e}")
    else:
        validation_issues.append("❌ PyTorch not installed")

    # Verify critical libraries
    critical_libs = {
        'sklearn': 'scikit-learn',
        'pandas': 'pandas', 
        'numpy': 'numpy',
        'rich': 'rich'
    }
    
    for lib, install_name in critical_libs.items():
        try:
            __import__(lib)
            print(f"✅ {install_name} available")
        except ImportError:
            validation_issues.append(f"❌ {install_name} not installed")

    # Verify optional libraries
    optional_libs = {
        'xgboost': XGBOOST_AVAILABLE,
        'lightgbm': LIGHTGBM_AVAILABLE,
        'catboost': CATBOOST_AVAILABLE,
        'flaml': FLAML_AVAILABLE,
        'optuna': OPTUNA_AVAILABLE
    }

    for lib, available in optional_libs.items():
        if available:
            print(f"✅ {lib} available")
        else:
            print(f"⚠️ {lib} not available (optional)")

    # Verify data files
    data_file = "./data/SOL_USDT_20250613.csv"
    if os.path.exists(data_file):
        print(f"✅ Data file found: {data_file}")
    else:
        validation_issues.append(f"❌ Data file not found: {data_file}")

    # Verify directories
    dirs_to_check = ['./results', './logs', './checkpoints']
    for dir_path in dirs_to_check:
        if os.path.exists(dir_path):
            print(f"✅ Directory {dir_path} exists")
        else:
            try:
                os.makedirs(dir_path, exist_ok=True)
                print(f"✅ Directory {dir_path} created")
            except Exception as e:
                validation_issues.append(f"❌ Could not create directory {dir_path}: {e}")

    return validation_issues

def get_financial_baseline_params() -> Dict[str, Dict[str, Any]]:
    """
    Fallback function for financial baseline parameters
    Returns: Dict with optimized parameters for financial models
    """
    return {
        'SVR': {
            'params': {
                'kernel': 'rbf',
                'C': 2.0,
                'epsilon': 0.01,
                'gamma': 'scale'
            }
        },
        'RandomForest': {
            'params': {
                'n_estimators': 150,
                'max_depth': 15,
                'min_samples_split': 5,
                'min_samples_leaf': 2,
                'max_features': 'sqrt',
                'bootstrap': True,
                'random_state': 42
            }
        },
        'XGBoost': {
            'params': {
                'n_estimators': 150,
                'max_depth': 8,
                'learning_rate': 0.1,
                'subsample': 0.8,
                'colsample_bytree': 0.8,
                'reg_alpha': 0.1,
                'reg_lambda': 0.1,
                'random_state': 42
            }
        },
        'LightGBM': {
            'params': {
                'n_estimators': 150,
                'max_depth': 8,
                'learning_rate': 0.1,
                'subsample': 0.8,
                'colsample_bytree': 0.8,
                'reg_alpha': 0.1,
                'reg_lambda': 0.1,
                'random_state': 42,
                'verbose': -1
            }
        },
        'MLPRegressor': {
            'params': {
                'hidden_layer_sizes': (100, 50),
                'activation': 'relu',
                'alpha': 0.01,
                'learning_rate_init': 0.01,
                'max_iter': 500,
                'early_stopping': True,
                'validation_fraction': 0.1,
                'n_iter_no_change': 20,
                'random_state': 42
            }
        }
    }

def emergency_fallback_models(X_train, y_train, X_val, y_val) -> Dict[str, Any]:
    """
    Emergency models if everything fails
    Args:
        X_train, y_train, X_val, y_val: Training and validation data
    Returns: Dict with trained emergency models
    """
    fallback_models = {}

    try:
        # Simplest possible model
        from sklearn.linear_model import LinearRegression
        from sklearn.metrics import r2_score

        linear_model = LinearRegression()
        linear_model.fit(X_train, y_train)
        pred = linear_model.predict(X_val)
        r2 = r2_score(y_val, pred)

        fallback_models['EmergencyLinear'] = {
            'model': linear_model,
            'r2': r2,
            'type': 'sklearn'
        }
        print(f"✅ Emergency LinearRegression model: R² = {r2:.4f}")

    except Exception as e:
        print(f"❌ Even emergency model failed: {e}")

    return fallback_models

def check_hyperion_models() -> Dict[str, bool]:
    """
    Verify the status of Hyperion3 models individually
    Returns: Dict with status of each model
    """
    model_status = {}
    
    # PatchTST
    try:
        from hyperion3.models.transformers.patchtst import PatchTST
        model_status['patchtst'] = True
    except ImportError:
        model_status['patchtst'] = False
    
    # TFT
    try:
        from hyperion3.models.transformers.tft import TFTCryptoPredictor
        model_status['tft'] = True
    except ImportError:
        model_status['tft'] = False
    
    # Rainbow DQN
    try:
        from hyperion3.models.rl_agents.rainbow_dqn import RainbowTradingAgent
        model_status['rainbow_dqn'] = True
    except ImportError:
        model_status['rainbow_dqn'] = False
    
    # SAC
    try:
        from hyperion3.models.rl_agents.sac import SACTradingAgent
        model_status['sac'] = True
    except ImportError:
        model_status['sac'] = False
    
    # TD3
    try:
        from hyperion3.models.rl_agents.td3 import TD3TradingAgent
        model_status['td3'] = True
    except ImportError:
        model_status['td3'] = False
    
    # Ensemble Agent
    try:
        from hyperion3.models.rl_agents.ensemble_agent import EnsembleAgent
        model_status['ensemble_agent'] = True
    except ImportError:
        model_status['ensemble_agent'] = False
    
    return model_status

def get_available_hyperion_models() -> List[str]:
    """
    Get list of available Hyperion3 models
    Returns: List of available model names
    """
    status = check_hyperion_models()
    return [model for model, available in status.items() if available]

def print_hyperion_models_status():
    """Print detailed status of Hyperion3 models"""
    status = check_hyperion_models()
    available_count = sum(status.values())
    total_count = len(status)

    print(f"\n🤖 Hyperion3 Models Status: {available_count}/{total_count}")
    print("=" * 50)

    for model, available in status.items():
        status_icon = "✅" if available else "❌"
        print(f"{status_icon} {model.upper().replace('_', ' ')}")

    print("=" * 50)

    if available_count == total_count:
        print("🎉 All Hyperion3 models are available!")
    elif available_count > 0:
        print(f"⚠️ {available_count} of {total_count} models available")
    else:
        print("❌ No Hyperion3 model available")

    return status

def initialize_environment() -> Tuple[Dict[str, bool], Dict[str, Any], List[str]]:
    """
    Fully initialize the environment
    Returns: Tuple with (dependency_status, gpu_config, validation_issues)
    """
    print("🔍 Initializing Hyperion3 environment...")

    # 1. Verify and import dependencies
    dependency_status = check_and_import_dependencies()

    # 2. Configure GPU and hardware
    gpu_config = configure_gpu_for_models()

    # 3. Validate environment
    validation_issues = validate_environment_and_dependencies()

    if validation_issues:
        print("⚠️ Environment issues found:")
        for issue in validation_issues:
            print(f"  {issue}")
        print("⚠️ Continuing with limited functionality...")
    else:
        print("✅ Environment validated correctly")

    return dependency_status, gpu_config, validation_issues
