import EventService from '@/services/EventService.js';

export const namespaced = true

export const state = {
  input_data: {},
  comment: "",
  prediction: {},
  isAvailable_Prediction: false,
  isHistoryUpdated: false,
}

export const mutations = {
  UPDATE_WHOLE_STATE(state, history) {
    // updating the whole state with new-data
    if(history instanceof Object){
      Object.assign(state, history);
      state.isHistoryUpdated = true;
    }
  },

  UPDATE_INPUT_DATA(state, input_data) {
    // updating the whole state with new-data
    state.input_data = input_data;
  },
  
  UPDATE_COMMENT(state, comment) {
    // updating the whole state with new-data
    state.comment = comment;
  },

  RESET_COMMENT(state) {
    // updating the whole state with new-data
    state.comment = "";
  },

  UPDATE_PREDICTION(state, prediction) {
    // updating the whole state with new-data
    state.prediction = prediction;
  },

  RESET_PREDICTION(state) {
    // updating the whole state with new-data
    state.prediction = {};
  },

  UPDATE_ISAVAILABLE_PREDICTION(state, isAvaialable) {
    // updating the whole state with new-data
    state.isAvailable_Prediction = isAvaialable;
  },

  UPDATE_IS_HISTORY_UPDATED(state, isUpdated) {
    // updating the whole state with new-data
    state.isHistoryUpdated = isUpdated;
  }
}


export const actions = {
  updateWholeState({ commit }, costplan) {
    commit('UPDATE_WHOLE_STATE', costplan)
  },

  updateInputData({ commit }, input_data) {
    commit('UPDATE_INPUT_DATA', input_data)
  },

  updateComment({ commit }, comment) {
    commit('UPDATE_COMMENT', comment)
  },

  resetResponseArchive({ commit }) {
    commit('RESET_RESPONSEARCHIVE')
  },

  updatePrediction({ commit }, prediction) {
    commit('UPDATE_PREDICTION', prediction)
  },

  resetPrediction({ commit }) {
    commit('RESET_PREDICTION')
  },

  updateIsAvailablePrediction({ commit }, isAvaialable) {
    commit('UPDATE_ISAVAILABLE_PREDICTION', isAvaialable)
  },

  updateIsHistoryUpdated({ commit }, isUpdated) {
    commit('UPDATE_IS_HISTORY_UPDATED', isUpdated)
  },
}
