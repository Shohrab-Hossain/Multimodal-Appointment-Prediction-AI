// # ================================================================ #
// #    Author: Shohrab Hossain                                       #
// # ================================================================ #
// #                                                                  #
// #    Event Service Module:                                         #
// #        this module holds the functions to make api calls         #
// #                                                                  #
// # ================================================================ #


// importing libraries
import axios from 'axios'
import store from '@/store'
import router from '@/router'
import utils from '@/utils.js'
import FetchUtils from '@/services/FetchUtils.js'



// defining base url to make api calls
const baseURL = store.state.baseURL;

// defining ML model api
const mlServerURL = store.state.mlServerURL;

// // defining base url to make api calls
// const openai_api = store.state.openai_api;


// defining AXIOS api 
const connect_ml_server = axios.create({
  baseURL: mlServerURL,
  withCredentials: false, // the default is false
  headers: {
    'Accept': 'application/json',
    'Content-Type': 'application/json',
  },
  timeout: 40000
})




// defining AXIOS upload-api
// const connect_openai = axios.create({
//   baseURL: openai_api,
//   withCredentials: false, // the default is false
//   headers: {
//     Accept: 'application/json',
//     'Content-Type': 'multipart/form-data',
//   },
//   timeout: 40000
// })




// -------------------------------------------------------------|
//                                                              |
//    Information Extraction API                                |
//                                                              |
// -------------------------------------------------------------|
async function generate_comment(payload){
  try {
    const res = await connect_ml_server.post('/api/generate-comment', payload);
    
    if (res.data) store.dispatch('HomeViewStore/updateComment', res.data["generated-comment"]);

    return res.data;

  } catch (error) {
    axiosErrorHandler(error);
    throw error;
  }
}





// -------------------------------------------------------------|
//                                                              |
//    Cost-Prediction api                                       |
//                                                              |
// -------------------------------------------------------------|
async function getPrediction (payload, where_to_push){
  try {
    const res = await connect_ml_server.post('/api/predict', payload);
    
    // server successfully processed the request and send the reply back
    if (res.data) {
      store.dispatch('HomeViewStore/updatePrediction', res.data);
      store.dispatch('HomeViewStore/updateIsAvailablePrediction', true);
    }

    // after each response generation storing the result locally
    FetchUtils.storeHistoryLocally(where_to_push);

    return res.data;

  } catch (error) {
    axiosErrorHandler(error);
    throw error;
  }
}




// -------------------------------------------------------------|
//                                                              |
//    Exporting the module                                      |
//                                                              |
// -------------------------------------------------------------|

export default {
  generate_comment,
  getPrediction,
}





// -------------------------------------------------------------|
//                                                              |
//    Custom functions definition area                          |
//                                                              |
// -------------------------------------------------------------|


// this function handles all the AXIOS error and flashes the error as notification modal
function axiosErrorHandler (error){
  // defining the error message
  let errorMessage = {catagory: 'error', title: '', message: ''};

  // adding custom message for more detailed notification
  if (error.response) {        // The request was made and the server responded with a status code that falls out of the range of 2xx
    errorMessage.title   = `Server replied with an Error Code : ${error.response.status}`;
    errorMessage.message = `Request send to the server and the server replied with an error. \n ${JSON.stringify(error.response.data)}`;
  } else if (error.request) {  // The request was made but no response was received `error.request` is an instance of XMLHttpRequest in the browser and an instance oF http.ClientRequest in node.js
    errorMessage.title   = `No response from the server`;
    errorMessage.message = `Request send to the server but the server did not sent any response. \n ${JSON.stringify(error.request)}`;
  } else {                     // Something happened in setting up the request that triggered an Error
    console.log('Error', error.message);
    errorMessage.title   = `Connection Problem`;
    errorMessage.message = `Error occured while stablishing connection with the server. \n ${error.message}`;
  }

  // adding the error to notification store, from where the modal will be flashed
  store.dispatch('notificationStore/showNotification', errorMessage);
}
