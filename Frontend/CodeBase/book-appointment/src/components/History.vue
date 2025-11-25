<template>
  <div>
    <a class="float-end history-icon-sh align-middle" data-bs-toggle="offcanvas" href="#offcanvas_sh" role="button" aria-controls="offcanvas_sh">
      <span class="shadow p-2 bg-body-tertiary rounded">
        <i class="fa-solid fa-bookmark fa-fw"></i>
      </span>
    </a>

    <div class="offcanvas offcanvas-end" tabindex="-1" id="offcanvas_sh" aria-labelledby="offcanvasLabel_sh">
      <div class="offcanvas-header">
        <h5 class="offcanvas-title offcanvas-title-sh" id="offcanvasLabel_sh">
          <i class="fa-regular fa-bookmark fa-fw"></i>
          <span> History ({{history.length}})</span>
        </h5>
        <button type="button" class="btn-close" data-bs-dismiss="offcanvas" aria-label="Close"></button>
      </div>

      <div class="offcanvas-body">
        <div class="history-sh">
          <div v-for="(each_history, index) in historyReversed" :key="index">
            <div @click="get_prediction_from_history(index)"  class="single-history-sh">
              
              <div class="time-ago-sh">
                <i class="fa-regular fa-clock fa-fw"></i>
                {{ timeago[index] }}
              </div>
              <div class="costplan-content-sh">
                {{ each_history.input_text ? truncateText(each_history.input_text) : each_history.input_data }}
              </div>

            </div>

            <hr>

          </div>
        </div>
        
        
      </div>
    </div>
  </div>
</template>
  
<script lang="js">
import { mapState, mapActions } from 'vuex'
export default {
  name: 'History',

  props: {},

  data (){
    return {
      historyIndex: '',
      timeago: [],
    }
  },

  methods: {
    ...mapActions('HomeViewStore', ['updateWholeState']),

    get_prediction_from_history(index){
      this.historyIndex = index

      // extracting  cost plan from history
      this.updateWholeState(this.historyReversed[index])

      // closing the canvas manually
      this.closeOffcanvas()
    },

    closeOffcanvas() {
      // Remove inline styles from the body
      document.body.style.overflow = '';
      document.body.style.paddingRight = '';

      // closing the offcanveas manually
      var offcanvasElement = document.getElementById('offcanvas_sh');
      
      // Get existing offcanvas instance
      const offcanvas = bootstrap.Offcanvas.getInstance(offcanvasElement);
      
      // if instance exists, hide it
      if (offcanvas) offcanvas.hide();
    },

    generate_timeago_string(timestamp) {
      const seconds = Math.floor((new Date().getTime() - timestamp) / 1000);

      // Define time intervals in seconds
      const intervals = {
        year: 31536000,
        month: 2592000,
        week: 604800,
        day: 86400,
        hour: 3600,
        minute: 60,
        second: 1
      };

      // Find the largest interval that fits the time difference
      for (const [intervalName, intervalSeconds] of Object.entries(intervals)) {
        const intervalCount = Math.floor(seconds / intervalSeconds);
        if (intervalCount >= 1) {
          return `${intervalCount} ${intervalName}${intervalCount > 1 ? 's' : ''} ago`;
        }
      }

      return 'Just now'; // If less than a second ago
    },

    convert_timestamp_to_timeago(){
      let timestamp = this.historyReversed.map(hist => hist.timestamp)
      this.timeago = timestamp.map(this.generate_timeago_string)
    },

    truncateText(text){
      let words = text.split(' ');

      let truncate_upto = 30;

      if(words.length > truncate_upto) return words.slice(0,truncate_upto).join(' ') + ' . . .'
      else return text
    },

  },

  computed: {
    ...mapState('HistoryStore', ['history']),

    historyReversed(){
      // reversing the history to get the closest history first
      return [...this.history].reverse()
    },
  },

  created() {
    this.convert_timestamp_to_timeago()

    // Update time every second
    this.timer = setInterval(this.convert_timestamp_to_timeago, 1000);
  },

  destroyed() {
    // Clear the interval when the component is destroyed
    clearInterval(this.timer);
  },
  

  beforeUnmount(){
    // if offcanvas is open, then this will amanually close the offcanvas
    this.closeOffcanvas()
  },

  components: {},
      
  }
</script>
  
<style lang="scss" scoped>
  .history-icon-sh {
    font-size: 1.6rem;
    color: #7c7f87;
    // margin-top: 20px;
    margin-right: 15px;
  }

  .offcanvas-header .offcanvas-title-sh {
    font-family: monospace;
    font-weight: bold;
    /* text-shadow: 3px 3px 4px #9d9ce3; */
  }

  .offcanvas-body {
    .history-sh {
      text-align: left;

      .single-history-sh {
        padding: 15px 10px;
        .time-ago-sh {
          font-size: 0.9rem;
          font-family: 'Poppins';
          opacity: 0.6;
        }

        .costplan-content-sh {
          padding-top: 8px;
          font-size: 1.0rem;
          font-family: 'Andika New Basic';
        }
      }

      .single-history-sh:hover {
        cursor: pointer;
        background-color: #edecec;
        box-shadow: 4px 4px 8px 2px #e9e2e2;
      }
    }
  }

  // .description-sh {}

</style>