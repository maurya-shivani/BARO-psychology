$(document).ready(function () {

  eel.init()()
  $(".text").textillate({
    loop: true,
    speed: 1500,
    sync: true,
    in: {
      effect: "bounceIn",
    },
    out: {
      effect: "bounceOut",
    },
  });

  $(".siri-message").textillate({
    loop: true,
    sync: true,
    in: {
      effect: "fadeInUp",
      sync: true,
    },
    out: {
      effect: "fadeOutUp",
      sync: true,
    },
  });

  var siriWave = new SiriWave({
    container: document.getElementById("siri-container"),
    width: 800,
    height: 200,
    style: "ios9",
    amplitude: "1",
    speed: "0.30",
    autostart: true,
    // waveColor: "#ff0000",
    // waveOffset: 0,
    // rippleEffect: true,
    // rippleColor: "#ffffff",
  });

  $("#MicBtn").click(function () {
    eel.play_assistant_sound();
    $("#Oval").attr("hidden", true);
    $("#SiriWave").attr("hidden", false);
    eel.takeAllCommands()();
  });

  function doc_keyUp(e) {
    // this would test for whichever key is 40 (down arrow) and the ctrl key at the same time
    if (e.key === "j" && e.metaKey) {
      eel.play_assistant_sound();
      $("#Oval").attr("hidden", true);
      $("#SiriWave").attr("hidden", false);
      eel.takeAllCommands()()
    }
  }
  document.addEventListener("keyup", doc_keyUp, false);

  function PlayAssistant(message) {
    if (message != "") {
      $("#Oval").attr("hidden", true);
      $("#SiriWave").attr("hidden", false);
      eel.takeAllCommands(message);
      $("#chatbox").val("");
      $("#MicBtn").attr("hidden", false);
      $("#SendBtn").attr("hidden", true);
    } else {
      console.log("Empty message, nothing sent."); // Log if the message is empty
    }
  }

  function ShowHideButton(message) {
    if (message.length == 0) {
      $("#MicBtn").attr("hidden", false);
      $("#SendBtn").attr("hidden", true);
    } else {
      $("#MicBtn").attr("hidden", true);
      $("#SendBtn").attr("hidden", false);
    }
  }

  $("#chatbox").keyup(function () {
    let message = $("#chatbox").val();
    console.log("Current chatbox input: ", message); // Log input value for debugging
    ShowHideButton(message);
  });

  $("#SendBtn").click(function () {
    let message = $("#chatbox").val();
    PlayAssistant(message);
  });

  $("#chatbox").keypress(function (e) {
    key = e.which;
    if (key == 13) {
      let message = $("#chatbox").val();
      PlayAssistant(message);
    }
  });

  // Real-time metrics update handler
  window.updateRealtimeMetrics = function(metrics) {
    if (metrics) {
      // Update CPU
      $("#cpu-percent").text(metrics.cpu.toFixed(1) + "%");
      $("#cpu-progress").css("width", metrics.cpu + "%").attr("aria-valuenow", metrics.cpu);
      
      // Update Memory
      $("#memory-percent").text(metrics.memory.toFixed(1) + "%");
      $("#memory-progress").css("width", metrics.memory + "%").attr("aria-valuenow", metrics.memory);
      
      // Update Disk
      $("#disk-percent").text(metrics.disk.toFixed(1) + "%");
      $("#disk-progress").css("width", metrics.disk + "%").attr("aria-valuenow", metrics.disk);
      
      // Update Network
      $("#network-sent").text(metrics.network_sent.toFixed(2) + " MB");
      $("#network-recv").text(metrics.network_recv.toFixed(2) + " MB");
      
      // Update Timestamp
      $("#metrics-timestamp").text(metrics.timestamp);
    }
  };

  // Start monitoring function
  window.startMonitoring = function() {
    eel.start_realtime_monitoring()().then(function(result) {
      if (result) {
        $("#start-monitoring-btn").hide();
        $("#stop-monitoring-btn").show();
        console.log("Real-time monitoring started");
      }
    });
  };

  // Stop monitoring function
  window.stopMonitoring = function() {
    eel.stop_realtime_monitoring()().then(function(result) {
      if (result) {
        $("#start-monitoring-btn").show();
        $("#stop-monitoring-btn").hide();
        console.log("Real-time monitoring stopped");
      }
    });
  };

  // Load initial metrics when panel is opened
  $("#realtimeMetricsPanel").on("show.bs.offcanvas", function() {
    eel.get_system_metrics()().then(function(metrics) {
      if (metrics) {
        // Update CPU
        $("#cpu-percent").text(metrics.cpu_percent.toFixed(1) + "%");
        $("#cpu-progress").css("width", metrics.cpu_percent + "%").attr("aria-valuenow", metrics.cpu_percent);
        
        // Update Memory
        $("#memory-percent").text(metrics.memory_percent.toFixed(1) + "%");
        $("#memory-progress").css("width", metrics.memory_percent + "%").attr("aria-valuenow", metrics.memory_percent);
        $("#memory-details").text(`Available: ${metrics.memory_available_gb.toFixed(2)} GB / Total: ${metrics.memory_total_gb.toFixed(2)} GB`);
        
        // Update Disk
        $("#disk-percent").text(metrics.disk_percent.toFixed(1) + "%");
        $("#disk-progress").css("width", metrics.disk_percent + "%").attr("aria-valuenow", metrics.disk_percent);
        $("#disk-details").text(`Free: ${metrics.disk_free_gb.toFixed(2)} GB / Total: ${metrics.disk_total_gb.toFixed(2)} GB`);
        
        // Update Network
        $("#network-sent").text(metrics.network_sent_mb.toFixed(2) + " MB");
        $("#network-recv").text(metrics.network_recv_mb.toFixed(2) + " MB");
        
        // Update Process Count
        $("#process-count").text(metrics.process_count);
        
        // Update Timestamp
        const now = new Date();
        $("#metrics-timestamp").text(now.toLocaleTimeString());
      }
    });
  });
});
