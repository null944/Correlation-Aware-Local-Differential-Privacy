%% ==========================================================
%                GLOBAL STYLE CONTROL

%% ==========================================================

% ---------- Font ----------
FONT_NAME  = 'Times New Roman';
%LABEL_FS   = 28;
LABEL_FS   = 22;
%AXIS_FS   = LABEL_FS - 4;
AXIS_FS = 20
%LEGEND_FS = LABEL_FS - 2;
LEGEND_FS = 18;
%TITLE_FS  = LABEL_FS + 2;
TITLE_FS  = 24;
% ---------- Line ----------
LINE_WIDTH  = 2;
%MARKER_SIZE = 20;
MARKER_SIZE = 14;
% ---------- Colors ----------
COLOR_OUE  = [0.6235, 0, 0];
COLOR_AOUE = [0.0, 0.227, 0.459];

% ---------- Layout ----------
y_offset = 0.3;
SUB_WIDTH  = 0.236220472440945;
SUB_HEIGHT = 0.332753710261639;

% ---------- X ticks ----------
XTICKS = 0:0.1:1.5;
XTICK_LABELS = {'0','','','','','0.5','','','','','1','','','','','1.5'};

%% ==========================================================
% Data
%% ==========================================================

epsilon = [0.1 0.2 0.4 0.8 1 1.2 1.5];

MSE_OUE1 = [0.042421036,
0.009971512,
0.00053574,
0.000132426,
8.20E-05,
5.62E-05,
3.23E-05,
];
MSE_OUE2 = [0.006363706,
0.000428396,
0.000104282,
2.48E-05,
1.46E-05,
1.02E-05,
5.93E-06,
];

MSE_AOUE1 = [0.002478465,
0.000283162,
7.42E-05,
2.16E-05,
1.31E-05,
8.67E-06,
4.90E-06,
];

MSE_AOUE2 = [2.75E-05,
6.70E-06,
1.13E-06,
4.39E-08,
4.32E-08,
3.94E-08,
3.98E-08,
];

%% ==========================================================
% Figure
%% ==========================================================

figure;
set(gcf,'renderer','painters');

%% ==========================================================
% (a) Adult Dataset
%% ==========================================================

subplot(1,2,1);

pos = get(gca,'Position');
set(gca,'Position',[pos(1)+0.1, pos(2)+y_offset, SUB_WIDTH, SUB_HEIGHT]);

h1 = plot(epsilon,MSE_OUE1,'-o','Color',COLOR_OUE,'DisplayName','OUE');
hold on;
h2 = plot(epsilon,MSE_AOUE1,'-s','Color',COLOR_AOUE,'DisplayName','AOUE');


set(gca,'FontName',FONT_NAME,'FontSize',AXIS_FS);

xlabel('Privacy Budget $\epsilon$','Interpreter','latex','FontSize',LABEL_FS);
ylabel('Mean Square Error','FontSize',LABEL_FS);

grid on; box on;

% ticks
xticks(XTICKS);
xticklabels(XTICK_LABELS);
set(gca,'XTickLabelRotation',0);
set(gca,'YTickLabelRotation',0);

set([h1 h2],'LineWidth',LINE_WIDTH,'MarkerSize',MARKER_SIZE);

legend('Location','NorthEast','FontSize',LEGEND_FS);

ylim([0 0.05]);

text(0.75,-0.013,'(a) Adult Dataset',...
    'HorizontalAlignment','center',...
    'FontWeight','bold',...
    'FontSize',TITLE_FS,...
    'FontName',FONT_NAME);

%% ==========================================================
% (b) Diabetes Dataset
%% ==========================================================

subplot(1,2,2);

pos = get(gca,'Position');
set(gca,'Position',[pos(1), pos(2)+y_offset, SUB_WIDTH, SUB_HEIGHT]);

h1 = plot(epsilon,MSE_OUE2,'-o','Color',COLOR_OUE,'DisplayName','OUE');
hold on;
h2 = plot(epsilon,MSE_AOUE2,'-s','Color',COLOR_AOUE,'DisplayName','AOUE');

set(gca,'FontName',FONT_NAME,'FontSize',AXIS_FS);

xlabel('Privacy Budget $\epsilon$','Interpreter','latex','FontSize',LABEL_FS);
ylabel('Mean Square Error','FontSize',LABEL_FS);

grid on; box on;

xticks(XTICKS);
xticklabels(XTICK_LABELS);
set(gca,'XTickLabelRotation',0);
set(gca,'YTickLabelRotation',0);

set([h1 h2],'LineWidth',LINE_WIDTH,'MarkerSize',MARKER_SIZE);

legend('Location','NorthEast','FontSize',LEGEND_FS);

%yticks(0:0.0005:0.002);
%yticklabels({'0','0.0005','0.0010','0.0015','0.0020'});
ylim([0 0.007]);

text(0.75,-0.0018,'(b) Diabetes Dataset',...
    'HorizontalAlignment','center',...
    'FontWeight','bold',...
    'FontSize',TITLE_FS,...
    'FontName',FONT_NAME);