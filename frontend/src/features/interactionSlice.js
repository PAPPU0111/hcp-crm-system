import { createSlice } from '@reduxjs/toolkit';

const initialState = {
  hcp_name: '',
  interaction_type: '',
  date: '',
  time: '',
  attendees: [],
  topics_discussed: [],
  materials_shared: [],
  samples_distributed: [],
  sentiment: '',
  outcomes: '',
  follow_up_actions: [],
  loading: false,
  error: null,
  lastAction: null
};

const interactionSlice = createSlice({
  name: 'interaction',
  initialState,
  reducers: {
    updateInteraction: (state, action) => {
      // Only update the data fields, preserve loading/error
      const { loading, error, lastAction, ...dataFields } = action.payload;
      return { 
        ...state, 
        ...dataFields,
        loading: false,
        error: null,
        lastAction: action.payload.action || state.lastAction
      };
    },
    setLoading: (state, action) => {
      state.loading = action.payload;
    },
    setError: (state, action) => {
      state.error = action.payload;
      state.loading = false;
    },
    setLastAction: (state, action) => {
      state.lastAction = action.payload;
    },
    clearForm: (state) => {
      return { ...initialState };
    }
  }
});

export const { updateInteraction, setLoading, setError, setLastAction, clearForm } = interactionSlice.actions;
export default interactionSlice.reducer;