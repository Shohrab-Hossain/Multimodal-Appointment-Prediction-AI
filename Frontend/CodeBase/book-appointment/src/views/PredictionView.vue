<template>
  <div class="wrapper-sh">

    <div class="container">
      <div class="row">
        <div class="col history-sh">
          <History />
        </div>
      </div>

      <GetInputData />
    </div>

  </div>
</template>

<script lang="js">

import { mapState } from 'vuex'

import GetInputData from '@/components/GetInputData.vue'
import History from '@/components/History.vue'

export default {
  name: 'PredictionView',

  data() { 
    return {
      showChat: true,
    }
  },

  methods: {},

  computed: {
    ...mapState('HomeViewStore', ['response', 'isAvailable_Prediction']),
  },

  components: {
    History,
    GetInputData,
  }
}
</script>

<style scoped lang="scss">

body {
  background-color: #ffffff;
}

.wrapper-sh {
  // padding-top: 25px;
  background-color: rgb(255 255 255);

  .history-sh {
    margin-top: 20px;
  }
}

</style>
