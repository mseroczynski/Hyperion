#!/usr/bin/env python3
"""
SAC Agent Wrapper for Hyperparameter Optimization
Bridges the gap between the optimization framework and SAC agent's native environment
"""

import numpy as np
import pandas as pd
from typing import Dict, Any, Optional


class SACTradingWrapper:
    """Wrapper that allows using SAC Agent in the optimization framework"""

    def __init__(self,
                 state_dim: int,
                 hidden_dims: tuple,
                 gamma: float = 0.99,
                 tau: float = 0.005,
                 alpha: float = 0.2,
                 batch_size: int = 256,
                 replay_buffer_size: int = 100000):
        """
        Initialize SAC wrapper for trading

        Args:
            state_dim: State dimension (adjusted internally)
            hidden_dims: Hidden layer dimensions
            gamma: Discount factor
            tau: Soft update factor
            alpha: Entropy coefficient
            batch_size: Batch size
            replay_buffer_size: Replay buffer size
        """
        try:
            from hyperion3.models.rl_agents.sac import SACAgent

            # Create SAC agent with appropriate dimensions
            # SAC expects action_dim=1 for continuous actions
            self.agent = SACAgent(
                state_dim=state_dim,
                action_dim=1,  # Continuous action for position
                hidden_dims=hidden_dims,
                gamma=gamma,
                tau=tau,
                alpha=alpha,
                batch_size=batch_size,
                replay_buffer_size=replay_buffer_size
            )
            
            self.initialized = True
            
        except Exception as e:
            print(f"❌ Error initializing SAC Agent: {e}")
            self.agent = None
            self.initialized = False
    
    def act(self, state: np.ndarray, deterministic: bool = False) -> np.ndarray:
        """
        Select action using the SAC agent

        Args:
            state: Environment state
            deterministic: Whether to use deterministic selection

        Returns:
            Continuous action between -1 and 1
        """
        if not self.initialized:
            return np.array([0.0])  # Neutral action by default

        try:
            # Ensure state has the correct shape
            if len(state.shape) == 1:
                state = state.reshape(1, -1)

            # If state is too small, pad it
            expected_dim = self.agent.state_dim
            if state.shape[1] < expected_dim:
                # Pad with zeros
                padding = np.zeros((state.shape[0], expected_dim - state.shape[1]))
                state = np.concatenate([state, padding], axis=1)
            elif state.shape[1] > expected_dim:
                # Truncate
                state = state[:, :expected_dim]

            # Use SAC agent to get action
            action = self.agent.act(state.flatten(), deterministic=deterministic)

            return action

        except Exception as e:
            print(f"⚠️ Warning in SACTradingWrapper.act: {e}")
            return np.array([0.0])  # Neutral action by default

    def select_action(self, state: np.ndarray, add_noise: bool = True) -> np.ndarray:
        """Compatible with other agents' interface"""
        return self.act(state, deterministic=not add_noise)

    def get_action(self, state: np.ndarray) -> np.ndarray:
        """Compatible with other agents' interface"""
        return self.act(state, deterministic=False)


def create_sac_trading_agent(config: Dict[str, Any]) -> Optional[SACTradingWrapper]:
    """
    Create SAC agent configured for trading

    Args:
        config: Agent configuration dict

    Returns:
        Configured SACTradingWrapper or None on error
    """
    try:
        # Default configuration values
        default_config = {
            'state_dim': 50,  # Default dimension
            'hidden_dims': (256, 256),
            'gamma': 0.99,
            'tau': 0.005,
            'alpha': 0.2,
            'batch_size': 256,
            'replay_buffer_size': 100000
        }
        
        # Merge with provided configuration
        final_config = {**default_config, **config}
        
        # Crear wrapper
        wrapper = SACTradingWrapper(**final_config)
        
        if wrapper.initialized:
            return wrapper
        else:
            print("❌ Failed to initialize SAC trading wrapper")
            return None
            
    except Exception as e:
        print(f"❌ Error creating SAC trading agent: {e}")
        return None
