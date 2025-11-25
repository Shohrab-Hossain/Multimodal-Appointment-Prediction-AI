<template>
  <div class="wrapper-sh">
    <div class="container" >
      <div class="row align-items-center justify-content-center" id="tabular_input_fixedHeight_sh">
        <div class="col-12">

          <div class="tabular-input-data-sh">

            <!-- <div class="row justify-content-center">
              <div class="col-lg-8 col-sm-12 text-end align-middle top-button-group-sh">
                <span class="toggle-button-sh" @click="sendDataToParent" type="button">
                  <i class="fa-regular fa-keyboard fa-fw"></i>
                </span>

                <span v-if="isAvailable_CostPrediction" class="view-result-button-sh " @click="viewResult" type="button">
                  <i class="fa-solid fa-circle-arrow-right fa-fw"></i>
                </span>
              </div>
            </div> -->
            
            <!-- Form Start -->
            <div class="row align-items-center justify-content-center">
              <div class="col-lg-8 col-sm-12">

                <form id="form_data_sh" @submit.prevent="submitForm">


                  <!-- date -->
                  <div class="row form-element-sh">
                    <div class="col-lg-4 col-sm-12 form-element-label-sh">
                      <label for="date" class="col-form-label"> Date </label>
                    </div>
                    <div class="col-lg-8 col-sm-12 justify-content-start form-element-input-sh">
                      <input v-model="date" class="form-control" type="date" id="date" required aria-describedby="date_HelpInline">

                      <!-- <span id="date_HelpInline" class="form-text"> Help Text. </span> -->
                    </div>
                  </div>

                  
                  <!-- slot_time -->
                  <div class="row form-element-sh">
                    <div class="col-lg-4 col-sm-12 form-element-label-sh">
                      <label for="slot_time" class="col-form-label"> Pick a Slot </label>
                    </div>

                    <div class="col-lg-8 col-sm-12 justify-content-start form-element-input-sh">
                      <select v-model="formDataSH.slot_time" class="form-select form-control" id="slot_time" required aria-describedby="slot_time_HelpInline">
                        <option value="" disabled selected> Select one </option>
                        <option v-for="(option, index) in options_slot_time" :key="index" :value="option"> {{option}} </option>
                      </select>

                      <!-- <span id="slot_time_HelpInline" class="form-text"> Help Text. </span> -->
                    </div>
                  </div>


                  <!-- concern -->
                  <div class="row form-element-sh">
                    <div class="col-lg-4 col-sm-12 form-element-label-sh">
                      <label for="concern" class="col-form-label"> Concern </label>
                    </div>
                    <div class="col-lg-8 col-sm-12 justify-content-start form-element-input-sh">
                      <select v-model="formDataSH.concern" class="form-select form-control" id="concern" required aria-describedby="concern_HelpInline">
                        <option value="" disabled selected> Select one </option>
                        <option v-for="(option, index) in options_concern" :key="index"> {{option}} </option>
                      </select>

                      <!-- <span id="concern_HelpInline" class="form-text"> Help Text. </span> -->
                    </div>
                  </div>


                  <!-- age -->
                  <div class="row form-element-sh">
                    <div class="col-lg-4 col-sm-12 form-element-label-sh">
                      <label for="age" class="col-form-label"> Age </label>
                    </div>
                    <div class="col-lg-8 col-sm-12 justify-content-start form-element-input-sh">
                      <div class="row">
                        <div class="col-12">
                          <input v-model="formDataSH.age" class="form-control" min="1" max="100" step="1" type="number" required id="customRange3" aria-describedby="age_HelpInline">
                        </div>
                        
                        <!-- <div class="col-lg-9 col-8 form-range-all-sh">
                          <input v-model="formDataSH.age" class="form-range" min="1" max="100" step="1" type="range" required id="customRange3" aria-describedby="age_HelpInline">
                        </div> -->
                      </div>

                      <!-- <span id="age_HelpInline" class="form-text"> Help Text. </span> -->
                    </div>
                  </div>


                  <!-- submitted_comment -->
                  <div class="row form-element-sh">
                    <div class="col-lg-4 col-sm-12 form-element-label-sh">
                      <label for="submitted_comment" class="col-form-label"> Comment </label>
                    </div>
                    <div class="col-lg-8 col-sm-12 justify-content-start form-element-input-sh">
                      <textarea 
                        v-model="formDataSH.submitted_comment" 
                        placeholder="Type some keyword or write with AI"
                        rows="8"
                        class="form-control" 
                        id="submitted_comment" required aria-describedby="submitted_comment_HelpInline">
                      </textarea>

                      
                      <div class="row form-text comment-bottom-nav-sh"> 
                        <div class="col-6">
                          <span v-if="formDataSH.submitted_comment.length" @click="clear_comment_field">
                            <i class="icon-sh fa-solid fa-delete-left fa-fw"></i>
                            Clear
                          </span>

                          <span v-else v-show="deleted_comment.length" @click="recover_comment_field">
                            <i class="icon-sh fa-solid fa-rotate fa-fw"></i>
                            Reset
                          </span>
                        </div>

                        <div class="col-6 text-end" >
                          <span v-if="!isGeneratingComment" v-show="is_comment_generation_required" @click="generate_comment_with_AI">
                            <i class="icon-sh fa-solid fa-wand-magic-sparkles fa-fw"></i>
                            Write with AI
                          </span>

                          <span v-else class="fa-beat-fade" style="--fa-animation-duration: 2s;">
                            <i class="icon-sh fa-solid fa-hourglass-half fa-flip fa-fw" style="--fa-flip-x: 1; --fa-flip-y: 0;"></i>
                            Generating Comment...
                          </span>
                        </div>
                      </div>


                      <!-- <span id="submitted_comment_HelpInline" class="form-text"> Help Text. </span> -->
                    </div>
                  </div>



                  <!-- submit -->
                  <div class="row justify-content-center form-element-sh">
                    <div class="col-lg-8 col-sm-10">                      
                      <button :disabled="isBookingAppointment" class="btn btn-success form-submit-button-sh" type="submit"> 
                        <span v-if="!isBookingAppointment">
                          <i class="fa-solid fa-calendar-check fa-fw"></i>
                          <span> Book Appointment </span>
                        </span>

                        <span v-if="isBookingAppointment" class="fa-beat-fade" style="--fa-animation-duration: 2s;">
                          <i class="fa-solid fa-spinner fa-spin-pulse fa-fw"></i>
                          <span> Booking Appointment... </span>
                        </span>
                      </button>
                    </div>
                  </div>
                    
                </form>
              </div>
            </div>
            <!-- ^ Form End -->

            <!-- Prediction Info Viewer -->
            <div class="continer row">
              <div class="col-lg-10 col-sm-12 mt-4 mb-4 mx-auto">
                  <div v-if="isAvailable_Prediction" id="prediction_result_sh">

                    <div class="prediction-table-heading-sh text-start mb-3">
                      Pridction Summary Table
                    </div>

                    <table class="table table-dark table-striped table-hover">
                      <tbody>
                        <tr  v-for="(key, i) in Object.keys(prediction)" :key="i">
                          <td class="table-key col-3">{{ key }}</td>
                          <td class="table-value col-9">{{ prediction[key] }}</td>
                        </tr>
                      </tbody>
                    </table>

                </div>
              </div>
            </div>
            <!-- ^ Prediction Info Viewer -->

          </div>

        </div>
      </div>
    </div>
  </div>
</template>
  
<script lang="js">

import { mapState, mapActions } from 'vuex'

import NProgress from 'nprogress'
import EventService from '@/services/EventService.js'
import FetchUtils from '@/services/FetchUtils.js'

export default {
  name: 'GetInputData',

  data() {
    return {
      // Check Vue-Store for the data

      options_slot_time: ['Afternoon', 'Evening', 'Morning'],
      options_concern: ["Alignment", "Checkup", "Cleaning", "Crown", "Filling", "Implant", "Orthodontics", "Pain", "Sensitivity", "Whitening"],

      date: new Date().toISOString().slice(0, 10),  // Default to today's date

      deleted_comment: '',

      formDataSH: {
        concern: '',
        slot_time: '',
        age: null,
        submitted_comment: '',
      },

      isBookingAppointment: false,
      isGeneratingComment: false,
    }
  },

  methods: {
    ...mapActions('HomeViewStore', ['updateInputData', 'updateIsHistoryUpdated']),
    
    submitForm(){
      NProgress.start();

      // updating status
      this.isBookingAppointment = true;

      // updating the input_data into store
      this.updateInputData(this.formDataSH)
      
      // creating payload to send to the server
      let payload = {
        'input_data': this.formDataSH
      }

      this.resetStore_for_newPrediction();

      // accessing local history and the length to trace the history update
      let hist = FetchUtils.fetchHistoryLocal()
      let where_to_push = hist.length

      // sending payload to the server
      EventService.getPrediction(payload, where_to_push)
          .then(res => {
            NProgress.done();
            this.isBookingAppointment = false;
          })
          .catch(err => {
            // updating status
            this.isBookingAppointment = false;
            NProgress.done()
          })

    },

    generate_comment_with_AI(){

      // creating payload to send to the server
      let payload = {
        'input_data': {
          'hints': this.formDataSH.submitted_comment.trim()
        }
      }

      // let is_generation_required = (this.formDataSH.submitted_comment.toLowerCase().trim() !== this.comment.toLowerCase().trim()) || (this.formDataSH.submitted_comment.trim() === '')

      if(this.is_comment_generation_required){
        NProgress.start();
        this.isGeneratingComment = true;

        EventService.generate_comment(payload)
            .then(res => {
              NProgress.done();
              this.formDataSH.submitted_comment = res["generated-comment"];
              this.isGeneratingComment = false;
            })
            .catch(err => {
              NProgress.done()
              this.isGeneratingComment = false;
            })
      }
    },

    clear_comment_field(){
      this.deleted_comment = this.formDataSH.submitted_comment;
      this.formDataSH.submitted_comment = ''
    },

    recover_comment_field(){
      this.formDataSH.submitted_comment = this.deleted_comment;
    },

    resetStore_for_newPrediction(){
      // reseting the prediction
      this.$store.dispatch('HomeViewStore/resetPrediction');

      // reseting the comment
      this.$store.dispatch('HomeViewStore/resetComment');
    },

    addFixedHeightTo_tabularInputWrapper() {
      // this function add a fixed height in chat-window for comment-wrapper
      let content = document.querySelector('#tabular_input_fixedHeight_sh');  // selecting the text-input-fixedHeight-sh id
      content.style.height = `calc( 93.95vh - ( ${this.Base_Navbar_Height} + ${this.Base_Footer_Height}) )`;  // this will keep the footer at the bottom of the page
    },

    update_FormData_from_store(){
      if (this.input_data instanceof Object) {
        let keys = Object.keys(this.formDataSH)

        keys.forEach(key => {
          let _data = this.input_data[key]
          if(_data) this.formDataSH[key] = _data
        })
      }
    },
  },

  computed: {
    ...mapState(['Base_Navbar_Height', 'Base_Footer_Height']),
    ...mapState('HomeViewStore', ['isAvailable_Prediction', 'isHistoryUpdated']),
    ...mapState('HomeViewStore', ['comment']),
    ...mapState('HomeViewStore', ['input_data', 'prediction']),

    is_comment_generation_required(){
      return (this.formDataSH.submitted_comment.toLowerCase().trim() !== this.comment.toLowerCase().trim()) || (this.formDataSH.submitted_comment.trim() === '')
    }

  },

  mounted(){

    this.update_FormData_from_store()

    // first time setting the height for new components
    // this.addFixedHeightTo_tabularInputWrapper();
  },

  created() {},

  watch: {
    // watching the isHistoryUpdated from store to update the form data
    isHistoryUpdated() {
      this.update_FormData_from_store();
      this.updateIsHistoryUpdated(false);
    }
  },

  components: {}
}
</script>
  
<style scoped lang="scss">
.wrapper-sh {
  // padding-top: 60px;
  // padding-bottom: 120px;
  // background-color: rgb(255, 246, 246);
  overflow-y: auto;
}

.tabular-input-data-sh {

  .top-button-group-sh {
    padding-top: 10px;
    padding-bottom: 10px;
    color: #7b7b7b;

    .toggle-button-sh {
      font-size: 1.5rem;
      padding: 4px 16px;
    }

    .view-result-button-sh {
      margin-left: 10px;
      font-size: 1.5rem;
      
    }
  }

  .top-button-group-sh  :hover {
    color: #012015;
  }

  #form_data_sh{
    .form-element-sh{
      margin-top: 25px;

      .form-element-label-sh{
        text-align: end;
        font-family: 'Poppins';
      }

      .form-element-input-sh{
        text-align: start;
        font-family: 'Poppins';
      }

      .form-range-all-sh {
        display: flex;
        flex-wrap: wrap;
        align-content: center;
      }

      .comment-bottom-nav-sh {
        margin: 15px 5px 0 0;
        font-family: 'Ubuntu', sans-serif;
        font-size: 1rem;
        color: #008681;
        user-select: none;

        span {
          cursor: pointer;

          .icon-sh {
            margin-right: 4px;
          }

          &:hover {
            font-weight: bold;
            color: rgb(0, 74, 127);
            text-shadow: 2px 2px 3px #c3c3c3;
          }
        }

        

      }

      .form-submit-button-sh{
        margin-top: 60px;
        padding: 15px;
        width: 300px;
        font-family: 'Space Grotesk';
        font-size: larger;
      }
    }
  }

  #prediction_result_sh {
    
    margin: 120px 0 200px 0;

    .prediction-table-heading-sh {
      font-size: 1.0rem;
      font-weight: bold;
      font-family: 'Roboto Slab';
      text-shadow: 2px 2px 4px #b4afaf;
    }

    .table-key {
      padding: 20px 0;
      font-family: 'Andika New Basic';
      text-transform: capitalize;
    }

    .table-value {
      padding: 20px 0;
      text-align: start;
      font-family: 'Ubuntu';
    }
  }

  .heading-sh {
    h1 {
      font-weight: bold;
      font-family: "Roboto Slab";
      letter-spacing: 1px;
      text-shadow: 2px 2px 4px #a19c9c;
    }

    div {
      padding-top: 15px;
      font-family: "Space Grotesk";
      opacity: 0.7;
    }
  }
}

// upto large breakpoint
@media (max-width: 992px){
  
  .wrapper-sh {
    padding-top: 40px;
    padding-bottom: 60px;

    #tabular_input_fixedHeight_sh{
      height: auto !important;
    }
  }

  #form_data_sh{
    .form-element-sh{
      margin-top: 35px !important;

      .form-element-label-sh{
        text-align: start !important;
        padding-bottom: 6px;
        padding-left: 15px;
      }
    }
  }
}

</style>
  