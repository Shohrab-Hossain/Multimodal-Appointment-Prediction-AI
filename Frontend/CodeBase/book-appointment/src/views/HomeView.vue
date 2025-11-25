<template>
  <div class="wrapper-sh">

    <div class="container">
      <div class="row align-items-center justify-content-center" id="homeview_fixedHeight_sh">
        <div class="col">

          <div class="row align-items-center justify-content-center">
            <div class="col-12">
              <div class="homepage-greeting-sh"> 
                <span class="welcome-sh"> Welcome to </span>
              
                <span class="title-sh"> Schedule.ai </span>

                <div class="moto-sh"> " Healthy Teeth, Happy Smiles, One Easy Booking at a Time... " </div>
              </div>

              <div class="button-group-sh">
                <div class="button-get-started-sh">
                  <button  @click="goto_chatView" class="btn btn-primary"> 
                    Get Started
                  </button>
                </div>
              </div>
            </div>
          </div>

        </div>
      </div>
      
      <!-- <div class="row">
        <div class="col history-sh">
          <History />
        </div>
      </div>

      <GetInputData /> -->
    </div>

  </div>
</template>

<script lang="js">

import { mapState } from 'vuex'

import GetInputData from '@/components/GetInputData.vue'
import History from '@/components/History.vue'

export default {
  name: 'HomeView',

  data() { 
    return {
      showChat: true,

      // previousBodyColor: '',
    }
  },

  methods: {
    goto_chatView(){
      this.$router.push({name: 'Prediction'})
    },

    addFixedHeightTo_homeViewWrapper() {
      // this function add a fixed height in chat-window for comment-wrapper
      let content = document.querySelector('#homeview_fixedHeight_sh');  // selecting the text-input-fixedHeight-sh id
      content.style.minHeight = `calc( 87.49vh - ( ${this.Base_Navbar_Height} + ${this.Base_Footer_Height}) )`;  // this will keep the footer at the bottom of the page
    },


    // changeBodyColor(state) {
    //   if(state==='enter'){
    //     this.previousBodyColor = document.body.style.backgroundColor
    //     document.body.style.backgroundColor = '#60a5ef';
    //   }
    //   if(state==='leave') document.body.style.backgroundColor = this.previousBodyColor;
    // }
  },

  computed: {
    ...mapState(['Base_Navbar_Height', 'Base_Footer_Height']),
    ...mapState('HomeViewStore', ['isAvailable_Prediction']),
  },

  mounted(){
    // first time setting the height for new components
    this.addFixedHeightTo_homeViewWrapper();

    // this.changeBodyColor('enter')
  },

  components: {
    History,
    GetInputData,
  }
}
</script>

<style scoped lang="scss">


.wrapper-sh {
  padding: 60px 0;
  // background-color: rgb(255 255 255);

  .homepage-greeting-video-sh {
    padding: 40px;
    video {
      width: 85%;
      height: auto;
      box-shadow: 2px 2px 10px 3px #b7d7ec;
    }
  } 

  .homepage-greeting-sh {
    padding: 20px 20px;

    .welcome-sh {
      font-size: 2.2rem;
      font-family:Montserrat Alternates ;
      // font-family: 'Acme';
      color: #0c3044a6;
    }

    .title-sh {
      font-size: 2.6rem;
      font-family: 'Space Grotesk';
      color: #0a2e41;
      text-shadow: 2px 2px 6px #0a2e4180;
    }

    .moto-sh {
      margin-top: 20px;
      font-size: 1.8rem;
      font-family: 'Caveat';
      color: #0d1d26ba;
    }
  }

  .button-group-sh {
    margin-top:  0px;
    
    button {
      padding: 15px 50px;
      font-size: 1.2rem;
      font-family: monospace;
      font-weight: bold;
    }

    .button-get-costplan-sh {
      color: #146618;
    }

    .button-get-started-sh {
      margin-top: 20px;
    }
  }
}

// upto large breakpoint
@media (max-width: 992px){
  .homepage-greeting-video-sh {
    padding: 10px;
    video {
      width: 100% !important;
    }
  }
}

</style>
