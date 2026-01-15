const { defineConfig } = require('@vue/cli-service')

module.exports = defineConfig({
  transpileDependencies: [],
  configureWebpack: {
    performance: {
      hints: false
    },
    optimization: {
      splitChunks: {
        minSize: 10000,
        maxAsyncRequests: 30,
        maxInitialRequests: 30,
      }
    }
  },
  chainWebpack: config => {
    // Попытка удалить progress плагин
    config.plugins.delete('progress')
    config.plugins.delete('prefetch')
    config.plugins.delete('preload')
  }
})
